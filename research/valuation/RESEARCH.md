# 企业盈利、估值与隐含盈利能力

## 结论及当前正式证据

- RD-VALUE-001：最低PE、最低PB、最高股息率48只相对研究域等权60日毛超额，2022—2024为+0.720/+2.483/+1.121%，2025为-4.194/-4.002/-4.023%。控制市值、成交额、波动、历史收益、股价及PE后，PB的60日偏秩相关均值-0.02639/-0.02822。股息率20日偏秩相关+0.0140/-0.0284，60日+0.0296/-0.0282（另控制PB）。极端低估值或高股息未证明跨期稳定增量。
- 当前权威成果为 Research PROD，发布 Git HEAD `f861b98e95695923d6259b64e73287b377841370`（2026-12-22 15:34 UTC）。2022—2024 Run `factor-exp-d008298e69fa46e3b576ece90ffafa3c` / Evaluation `eval-8d3b44f43b7e44f086dac54261978c1d`；2025 Run `factor-exp-974102c60ac64e318c70d95d88ff5503` / Evaluation `eval-513ead45d85741039688636bd8622a97`。两项 Task ID 等于各自 Run ID，均 SUCCEEDED，Result 和 Evaluation 存在。parent_run_id=null，source_run_ids/source_evaluation_ids为空，评价的 observation_source/return_source 只指向本组新版身份。
- 历史来源（不再作为必要消费者）：`exp-factor-f103eb8c627f4930939914d8ea34b6ea` / `eval-df6b6a2da7c94d3295e865a757cb0c6a`；`exp-factor-acdaa0fbf958486396d37b910d849148` / `eval-585ea5df232b49bf95b684e69c87a64c`。承接时从正式 API 取得旧生效配置及评价，独立提交相同经济条件。回收包 rd-valuation-adoption 的新旧 Evaluation metrics、tables 元数据逐项相等，条件分析2040/525行除身份字段外逐字段相等；不是所有底层事实逐行一致的证明，也不是新增独立样本外证据。今后按新版身份正式查询，无需历史 Mac rd-value-001/002 或承接包。

## 研究条件与复用方法

- Factor Experiment，all_equity、weekly；请求期2022-01-04至2024-09-13及2025-01-09至09-12，实际观察期2022-01-04至2024-09-09（136周）、2025-01-13至09-08（35周）。Universe：沪深CN equity、非ST、上市至少120交易日、20日平均成交额至少1000万元、收盘价至少3元、60日后复权收益至少-35%、PE_TTM及PB均至少1e-9，AND组合。观察证券日478801/125065；正式远期有效行956662/249672（两期限合计）。
- 配置：PE_TTM、PB、dividend_yield_ttm、market_cap取 equity_day_indicator；share_price取 equity_day_market.close；liquidity_20d为turnover_amount 20日均值；volatility_60d为price_change_ratio 60日收益波动；momentum_120d为close_hfq 120日收益跳过最近20日；recent_return_20d为close_hfq 20日收益。20/60交易日close_to_close毛收益，absolute及universe_equal_weight对照；两端各48只、十分组、HAC 12阶、95%置信水平。增量评价采用rank，控制上述市值、流动性、波动、两项历史收益、股价及其余估值项（PE与PB互控；股息率同时控制PE、PB）。完整参数、实际覆盖和指标以新版Result/Evaluation为准；outcome_as_of_ms=null，正式时间语义为session/native-label可见性，不是历史修订或接收延迟回放；未模拟账户成交、税费、可退出性或行业风险。
- RD-VALUE-002 为上述正式事实的仓库外条件分析，无独立 Run/Evaluation。通过正式 Result Query 读取 universe(member=true)、observations(market_cap,pe_ttm,pb)、forward_returns(对应 Evaluation、holding_20d/holding_60d)，按sample_id和instrument_key连接，保留三个因子均有限且严格为正的样本，远期缺失不补零。每观察日按市值升序三分、各组PB升序五分、各格PB/PE_TTM升序二分，排序并列用instrument_key升序，分组用numpy.array_split；各组、格、全域等权均值（各期限独立排除缺失）及中位数、亏损比例、有效数，最终日期等权比较。可按新版身份重新取得事实和复算，不依赖旧资产或临时包。
- 最低PB域高减低盈利代理60日平均毛收益差，小/中/大市值2022—2024为-0.364/+0.786/+0.762个百分点，2025为-1.753/+0.781/+0.784个百分点；高代理相对本市值组整体分别为+0.523/+2.038/+2.826及-1.823/-0.385/-1.610个百分点。局部相对弱者的优势不能替代与实际机会域比较。PB/PE_TTM仅在价格、股本、报告口径一致时近似TTM盈利/账面净资产，不引入独立质量信息，不能替代正式ROE或现金流。

## 暂停与恢复条件

不建立Account候选、不优化代理参数。本次不补跑RD-V01：Quant BACKLOG B-52684明确记录2026-12-21 PROD核心财务PIT覆盖不足、发布身份与Reader历史选择冲突及RD-V01首观察日失败；四项核心财务Product和18个专属Factor暂停消费，恢复延期。失败为历史能力反证而非可消费经济结果；无需保留旧失败任务作为运行依赖。待正式恢复并验证历史覆盖、陈旧性与版本可知性后，优先研究盈利持续性、经营现金创造、边际再投资回报与估值联合关系，控制行业、重叠远期收益、费用与可退出性，不以当前财务回填历史。与 `research/capital-distribution/RESEARCH.md` 联合使用：能预测企业行为或经营特征不等于能预测市场定价误差，现金返还与留存资本机会成本需共同评价。现有证据不证明独立可兑现收益。
