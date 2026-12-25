---
name: rd-research-io
description: Consume Quant Research PROD Experiment, Result and Evaluation for Codex RD; batch explicit requests, wait for existing tasks, read compact official metrics, save projected query responses for local economic analysis. Use for repeated research IO; not an economic method or engineering workflow.
---

# Research IO

共同治理与角色授权不变。此工具复用正式 HTTP，不计算经济指标或修改业务数据，不是必经流程。
在 InvestmentResearch 根目录使用已有分析环境：

```bash
PY=/srv/investment-research/research-env/bin/python
IO=.agents/skills/rd-research-io/scripts/research_io.py
OUT=/srv/investment-research/research-temp/<本次研究目录>
```

- 先读已发布的 Result / 明确指定的 Evaluation：`$PY "$IO" summary RUN --evaluation EVAL --out "$OUT"`。stdout 提供身份、条件、覆盖、正式 Factor/Account 核心指标与可用表；完整原文留在 OUT。未知/额外指标以 `--pick 'evaluation.metrics.<名称>.<字段>'` 或本地 Python 消费，`*` 可展开数组/映射。不要把未输出的指标视为不存在，也不要把 null 当零。
- 批量提交已设计好的独立请求：`$PY "$IO" submit "$OUT"/a.json "$OUT"/b.json --out "$OUT/batch"`。真实请求与返回保存于各子目录。提交一次；回执不明用保存的 UUID 与正式任务查询恢复，不重复提交。
- 回收已有任务：`$PY "$IO" collect "$OUT"/batch/*/receipt.json --wait-seconds 300`。等待由 Python 完成；再次执行 collect 不提交新实验。任务/评价失败与正式结果已发布是不同事实。
- 按需查询明细：`$PY "$IO" query RUN "$OUT/query.json" --out "$OUT/facts.json"`。query.json 是原正式 ResearchQuery 请求；stdout 只报告返回范围与条数。以实际研究问题自行在本机计算，必要时查询更多证据，按实际问题返回统计及必要反例，不默认把原始行送给模型。

短实验已设计好且无需中途经济判断时，可用同一条 `submit` 命令加 `--wait-seconds 300`，由程序在一次调用内提交并回收；只回收已返回回执的任务。长实验仍可分开 submit/collect，或继续其他研究。不要重新执行 submit 作为恢复方式。

- 批量比较只需指定指标时，在 `summary`、`collect` 或带等待的 `submit` 加 `--pick-only --pick 'evaluation.metrics.economy.subjects.*.cumulative_return'`（可重复 `--pick`，按真实结构选择），仅输出正式身份、显式选择的字段与必要任务回执，完整原文仍保存。默认摘要不变。
- 已有本次保存的原文，无需再次 HTTP：`$PY "$IO" inspect "$OUT/result.json" --evaluation "$OUT/evaluation.json" --pick-only --pick 'result.definition.configurations'`。明确选用本地实际文件，不自动选择旧评价或将本地副本当成最新事实。也可直接 import `projection` 进行本地提取。

脚本也可按需直接 import `call`、`query`、`submit`、`collect`、`result_summary`。跨期比较、统计、匹配、账户净收益解释及 S/P/O 研发由 RD 自主确定；正式评价可直接复用，不重新实现其经济语义。现有工具输出不足时使用正式 API，不扩建第二套 Research。
