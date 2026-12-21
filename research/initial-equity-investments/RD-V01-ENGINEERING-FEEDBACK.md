# Quant 工程问题反馈：RD-V01 财务历史版本歧义导致完整 Factor Experiment 失败

提交方：ResearchDesk；2026-12-21。性质：Discussion / 实际消费问题，非工程实施授权。

## 现场事实与复现入口

- PROD Research Release: `ab82286ef653a8c3a9c13e186600c5d471bebf48`（先前现场回执，2026-12-20 14:24:17 UTC 发布）。最新提供的源码 ZIP `quant-1221-1520.zip` 的 `GIT_STATUS.txt` HEAD 为 `b0597126cd73885db29fff3916420ce79f99f38f`，投资背景有未提交修改；部署与源码 HEAD 不同，不能视为已证明代码相同。
- task/run `exp-factor-451e2b166223469ca97d6a8aaf52fb55`；evaluation `eval-8ae28780c6664887b9e12f9990bef366`。实际请求见 `initial-factor-evidence-1221-152559.json` 中 `RD-V01.task.definition`（亦为 ResearchDesk 的 `research/initial-equity-investments/value-factor.json`）。
- FAILED，28.5714%，21.6375 s；observations 21.6037 s，Reader 6 次、19.1801 s；result_exists=false、evaluation_exists=false。错误：`ReaderUnsupportedError: income_statement: ambiguous historical Financial content version`。百分比不能单独确定实际失败日。
- 2026-04-01 至 2026-11-13，weekly，沪深动态上市域、上市满60交易日、非ST、20日平均成交额≥2000万、PE TTM≥0.01。ROE 和 accruals 及复合因子使用 report_types=['1']（ordinary_consolidated），report_start='2023-01-01'；未限制 company_types/period_types。正式 API 已接受请求，现无配置解析或非法报表类型证据。
- 同批 RD-R01 仅市场数据，成功。不能由此推断全部财务数据或 Reader 正确，也不能将 RD-V01 失败解释为价值因子经济失效。

## 源码与契约分析（基于最新提供源码，待部署实际证据）

`quant-data/src/quant_data/reader/domains/financials.py`：`_select_financial` 先按 pit_available_date≤as_of 选择可见记录；`_current` 按 `FINANCIAL_READER_GROUP_FIELDS`（instrument_key、report_period、report_type、company_type、period_type）分组，选最新来源公告日（actual_announcement_date 优先）；`_choice` 多记录时只接受决策日之前可用的最新 source_preference_events 对唯一内容的 PREFERRED，若不存在、UNRESOLVED 或同时指向多个内容，抛出本次精确错误。禁止使用当前 is_current_version 倒推历史。多个不同报表口径并不会仅因 report_type='1' 而被混在同一版本组。

`quant-data/src/quant_data/reader/domains/_financial_history.py` 及 `reader/contracts/financial.py`：批历史按实际决策日期独立选取，歧义在该日抛出。`quant-research/src/quant_research/calculation/research_only/history/_batch.py::HistoricalRecords.read` 调用正式 read_financial_history(...).at(context.trading_date)，`calculation/_inputs/_records.py::record_query` 传递实际字段、keys、报表范围。`component/factor/_algorithms/_financial.py::report_request` 明确约束 ordinary consolidated；`definitions/fundamental/ratios.py` 中 ROE 依赖 income_statement + balance_sheet，accruals 还依赖 cash_flow_statement。`experiment/_observation.py` 中 prepare/evaluate 异常可终止任务且未发布正式成果。

`quant-data/src/quant_data/products/financials/reports.py` 为报表身份及版本契约；`pipeline/publishing/financials/observations.py` 为实际内容观察及有日期的来源偏好事实；`quant-data/tests/test_financial_version_history.py` 的 `test_reader_pit_precedes_selection_and_does_not_retroactively_use_current`、`test_bound_financial_report_scope_and_batch_preference_reversal` 及同文件偏好时点测试明确要求历史歧义拒绝。这说明该异常与现有契约设计一致，不足以证明 Reader 有 Bug。

## 需要工程体系判定的根因及影响

1. 现场具体证券、会计口径、报告期、来源公告日、PIT 可用日期、first_observed_at、竞争内容、偏好事件及其可用日期；实际 Reader 请求 keys/date_axis/start/end/fields/report_scope 和决策日。附件 `rd-first-round-evidence.py` 提供正式 Calculation/Reader 只读最小复现，读取原异常栈帧的竞争行，不替换 Reader、不开新 Experiment。现场回执尚未取得。若数据或版本已经变化，不能将当前复现当作原任务当时的事实。
2. 查原 D4 BASE 及必要的上游来源事实、D4 发布与 DERIVED 一致性，确认竞争内容是合法但历史不可判定，还是发布、时间归属、偏好记录、布局读取或批历史实现偏差；核对 actual Release 与源码差异。当前无法指认证券、缺失事件或上游缺陷。
3. 若数据和 Reader 均忠实遵守契约，研究需要讨论现有契约下全市场部分财务事实不可判定时的正式消费能力：如何提供可追溯的不可用范围、原因和覆盖，同时保留无歧义事实及原有严格 AS_OF 语义。具体异常作用域、是否允许显式部分结果以及如何影响 Universe、复合因子和评价，由架构 AI 讨论、用户确认；本反馈不直接批准改成 NaN、跳过证券或变更异常行为。若发现实现偏差，先按已批准契约纠正并验证。

## 经济验收要求（待正式设计批准）

- 能解释原 RD-V01 失败的实际版本竞争，证据能区分同公告修订、可见时间、来源偏好和历史无证据情形；不任意选择行、不删改数据、不把今日 Current 或后来才知道的信息回填至历史，不降级为 LATEST 或静默跳过。
- 用历史歧义、后来偏好、同时冲突、无歧义证券、会计口径差异等代表案例验证单日和批历史消费一致；关联三大报表和财务因子/Research 消费；共享契约关联影响由工程体系判断。
- 在适用正式部署及单独 PROD 授权后，用原 RD-V01 定义重新提交并保留新旧身份、覆盖和不可用事实。若正式契约确认无法满足原研究目的，明确说明限制，不强行要求原实验成功。实际经济有效性由 ResearchDesk 后续独立研究。

不要求改 Quant 正式配置、Reader 或数据；不授权部署、数据重刷、真实交易、额外自动检查机制。建议由 Quant Data / Reader 主责牵头，Research 消费方协同 Discussion。
