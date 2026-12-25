"""Thin consumer of Quant Research HTTP. No economic calculation or policy."""
import argparse
import json
import sys
import time
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import Request, urlopen
from uuid import uuid4

BASE = "http://127.0.0.1:8374/api"
ACTIVE = {"QUEUED", "RUNNING", "PENDING"}


def call(path, body=None, *, timeout=120):
    """Return the original API JSON. Do not change the request or retry POST."""
    url = BASE + path
    req = Request(url, data=None if body is None else json.dumps(body).encode(),
                  headers={"Content-Type": "application/json"})
    try:
        with urlopen(req, timeout=timeout) as response:
            return json.load(response)
    except HTTPError as exc:
        raise RuntimeError(f"HTTP {exc.code} {path}: {exc.read().decode(errors='replace')}") from exc


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")


def endpoint(run_id):
    return "/results/" + quote(run_id, safe="")


def query(run_id, body, *, timeout=300):
    """Original Result Query response, for local analysis (not stdout)."""
    return call(endpoint(run_id) + "/query", body, timeout=timeout)


def pick(obj, names):
    return {name: obj[name] for name in names if name in obj}


def projection(obj, paths):
    """Select explicit dot paths; '*' traverses lists or mappings, retaining keys."""
    def walk(value, parts):
        if not parts:
            return value
        part, *tail = parts
        if part == "*" and isinstance(value, list):
            return [walk(x, tail) for x in value]
        if part == "*" and isinstance(value, dict):
            return {k: walk(v, tail) for k, v in value.items()}
        if isinstance(value, dict) and part in value:
            return walk(value[part], tail)
        return {"path_not_present": True}
    return {path: walk(obj, path.split(".")) for path in paths}


FACTOR_KEYS = ("configuration", "return_name", "observation_count",
               "valid_observation_count", "paired_count", "evaluation_start_date",
               "evaluation_end_date")
ACCOUNT_KEYS = ("subject", "period_kind", "start_date", "end_date", "actual_start_date",
                "actual_end_date", "complete_boundaries", "cumulative_return", "twr",
                "annualized_return", "max_drawdown", "annualized_volatility", "sharpe",
                "fees_cny", "market_turnover", "net_exposure_cny")


def metric_blocks(metrics):
    """Find formal factor/account metric layouts, without inferring values."""
    def describe(block):
        out = {"metric_keys": list(block)}
        rows = block.get("configurations")
        if isinstance(rows, list) and all(isinstance(r, dict) for r in rows):
            out["configurations"] = [
                {**pick(row, FACTOR_KEYS), **{k: pick(row[k], ("mean", "count", "icir", "positive_rate"))
                   for k in ("ic", "rank_ic", "top_return_by_observation", "long_short_by_observation")
                   if isinstance(row.get(k), dict)},
                 **({"relative_top_return_by_observation": {n: pick(v, ("mean", "count"))
                       for n, v in row["relative_top_return_by_observation"].items() if isinstance(v, dict)}}
                    if isinstance(row.get("relative_top_return_by_observation"), dict) else {})}
                for row in rows]
        rows = block.get("subjects")
        if isinstance(rows, list) and all(isinstance(r, dict) for r in rows):
            out["subjects"] = [pick(row, ACCOUNT_KEYS) for row in rows]
        return out
    return {"root": describe(metrics), "named": {name: describe(block)
            for name, block in metrics.items() if isinstance(block, dict)}}


def coverage_brief(value):
    """Select scalar coverage values and nested scalar coordinates; raw is retained."""
    if not isinstance(value, dict):
        return value
    return {k: coverage_brief(v) for k, v in value.items() if not isinstance(v, list)}


def summarize(result, evaluation=None, paths=(), *, pick_only=False):
    if pick_only:
        summary = {"run_id": result["run_id"]}
        if evaluation is not None:
            summary["evaluation_id"] = evaluation["evaluation_id"]
        summary["selected"] = projection({"result": result, "evaluation": evaluation}, paths)
        return summary
    definition = result["definition"]
    summary = {
        "run_id": result["run_id"],
        "definition": pick(definition, ("experiment_type", "name", "start_date", "end_date",
                                        "sampling", "record_mode", "outcome_as_of_ms")),
        "evaluation_ids": result["evaluation_ids"],
        "datasets": result.get("datasets"),
        "result_summary": coverage_brief(result.get("summary", {})),
    }
    if evaluation is not None:
        summary.update(evaluation_id=evaluation["evaluation_id"],
                       coverage=coverage_brief(evaluation.get("summary", {}).get("coverage")),
                       evaluation_tables=evaluation.get("definition", {}).get("evaluation_tables"),
                       tables=evaluation.get("tables"),
                       metrics=metric_blocks(evaluation["metrics"]))
    if paths:
        summary["selected"] = projection({"result": result, "evaluation": evaluation}, paths)
    return summary


def result_summary(run_id, evaluation_id, out, paths=(), *, pick_only=False):
    """Read published facts only. No automatic selection of an Evaluation."""
    out = Path(out)
    result = call(endpoint(run_id))
    write(out / "result.json", result)
    evaluation = None
    if evaluation_id is not None:
        evaluation = call(endpoint(run_id) + "/evaluations/" + quote(evaluation_id, safe=""))
        write(out / "evaluation.json", evaluation)
    return summarize(result, evaluation, paths, pick_only=pick_only)


def submit(request, out):
    """One explicit request, one POST; save request first for existing recovery."""
    request = dict(request)
    if "run_uuid" not in request:
        request["run_uuid"] = uuid4().hex
    out = Path(out)
    write(out / "request.json", request)
    receipt = call("/experiments", request)
    write(out / "receipt.json", receipt)
    return receipt


def collect(receipts, *, wait_seconds=0, interval=5, paths=(), pick_only=False):
    """Wait inside Python, then fetch only published Result/Evaluation documents."""
    pending = [(Path(p), read(p)) for p in receipts]
    deadline = time.monotonic() + wait_seconds
    reports = []
    while pending:
        remaining = []
        for path, receipt in pending:
            report = {"receipt": str(path)}
            try:
                state = call("/experiments/" + quote(receipt["task_id"], safe=""))
                write(path.parent / "status.json", state)
                if state["status"] in ACTIVE and time.monotonic() < deadline:
                    remaining.append((path, receipt))
                    continue
                report.update(pick(state, ("task_id", "run_id", "evaluation_id",
                    "status", "phase", "error", "result_exists", "evaluation_exists", "progress")))
                if state.get("result_exists"):
                    eid = receipt.get("evaluation_id") if state.get("evaluation_exists") else None
                    report["published"] = result_summary(
                        receipt["run_id"], eid, path.parent, paths, pick_only=pick_only)
                reports.append(report)
            except (OSError, RuntimeError, KeyError, ValueError) as exc:
                report["read_error"] = str(exc)
                reports.append(report)
        pending = remaining
        if pending:
            time.sleep(min(interval, max(0, deadline - time.monotonic())))
    return reports


def add_projection_args(parser):
    parser.add_argument("--pick", action="append", default=[])
    parser.add_argument("--pick-only", action="store_true",
                        help="return identity and explicitly selected fields, not the default summary")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    s = sub.add_parser("summary", help="read existing Result and optional explicit Evaluation")
    s.add_argument("run_id")
    s.add_argument("--evaluation")
    s.add_argument("--out", required=True, type=Path)
    add_projection_args(s)
    i = sub.add_parser("inspect", help="project explicitly supplied local Result/Evaluation documents; no HTTP")
    i.add_argument("result", type=Path)
    i.add_argument("--evaluation", type=Path)
    add_projection_args(i)
    b = sub.add_parser("submit", help="submit explicitly supplied request JSON files once")
    b.add_argument("requests", nargs="+", type=Path)
    b.add_argument("--out", required=True, type=Path)
    b.add_argument("--wait-seconds", type=float,
                   help="also collect successfully returned receipts within this wait budget")
    add_projection_args(b)
    c = sub.add_parser("collect", help="read existing receipts; never submit")
    c.add_argument("receipts", nargs="+", type=Path)
    c.add_argument("--wait-seconds", type=float, default=0)
    add_projection_args(c)
    q = sub.add_parser("query", help="save original query response, print only response metadata")
    q.add_argument("run_id")
    q.add_argument("request", type=Path)
    q.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    if args.command == "summary":
        value = result_summary(args.run_id, args.evaluation, args.out, args.pick,
                               pick_only=args.pick_only)
    elif args.command == "inspect":
        value = summarize(read(args.result), read(args.evaluation) if args.evaluation else None,
                          args.pick, pick_only=args.pick_only)
    elif args.command == "submit":
        value = []
        receipt_paths = []
        for i, request in enumerate(args.requests, 1):
            out = args.out / f"{i:02d}-{request.stem}"
            try:
                receipt = submit(read(request), out)
                receipt_path = out / "receipt.json"
                receipt_paths.append(receipt_path)
                value.append({"request": str(out / "request.json"),
                              "receipt_path": str(receipt_path), **receipt})
            except (OSError, RuntimeError, KeyError, ValueError) as exc:
                value.append({"request": str(out / "request.json"), "submit_error": str(exc)})
        if args.wait_seconds is not None:
            value = {"submissions": value, "collected": collect(
                receipt_paths, wait_seconds=args.wait_seconds, paths=args.pick,
                pick_only=args.pick_only)}
    elif args.command == "collect":
        value = collect(args.receipts, wait_seconds=args.wait_seconds, paths=args.pick,
                        pick_only=args.pick_only)
    else:
        response = query(args.run_id, read(args.request))
        write(args.out, response)
        value = {"path": str(args.out), **pick(response, ("available", "fields")),
                 "row_count": None if response.get("rows") is None else len(response["rows"])}
        if "source_scope" in response:
            value["source_scope"] = coverage_brief(response["source_scope"])
    print(json.dumps(value, ensure_ascii=False, separators=(",", ":")))


if __name__ == "__main__":
    main()
