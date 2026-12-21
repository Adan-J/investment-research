# Quant Research 专项业务验收：设计与证据计划

2026-12-21，ResearchDesk 独立经济消费者专项，不是正式工程实施或长期验收机制。目标是发现影响真实投资研究可信性、可交易性、资本效率或研究吞吐的实际问题。最终交付一份可转交 Quant 架构 AI 的 Markdown，按共同根因组织问题，分别给出事实、复现、经济影响、必要性、未验证与复验范围。本文件记录专项设计，不是验收已经完成的报告。

## 依据与边界

- 最新可得 ResearchDesk `research-desk-1221-1552.zip`：已读 `RESEARCH_DESK_INSTRUCTIONS.md`、`RESEARCH_WORK.md`、`RESEARCH_DELIVERY.md`、`RESEARCH_MEMORY.md`、`RESEARCH_RESUME.md` 与已有经济研究记录。新交付规范强调内联一键操作、简洁沟通、复杂证据 ZIP、优先正式 API 和按实际授权操作。1552 包尚未包含上一轮 detail patch 中的 DETAIL 文件及更新后的 RD-V01 反馈；不推断该 patch 是否已应用，不覆盖其目录。
- 最新可得 Quant `quant-1221-1520.zip`：HEAD b0597126cd73885db29fff3916420ce79f99f38f（投资背景本地修改）；既有 PROD 回执 HEAD ab82286ef653a8c3a9c13e186600c5d471bebf48（2026-12-20 14:24 UTC 发布）。二者不是同一版本。先读 AGENTS、ENGINEERING、ARCHITECTURE，再读 WORK、DELIVERY、COMMON_CONVENTIONS、Research CODE_MAP、Data Reader/Product 相关导航、投资背景、机器与环境事实；按场景核对正式实现及测试。当前 source discovery 104 Factor、12 Signal、6 Universe、5 Experiment、13 Evaluation；实际注册以此次现场 Discovery 为准。
- PROD Research Ubuntu `research1`，HTTP 127.0.0.1:8374，Release `/srv/quant_runtime/research/releases/research_console/`，Data Root `/srv/quant_data`；远程临时证据 `/srv/quant_remote_ops/`，Mac 输出 `/Users/jim/xx/quant_course/research-output-temp/`。历史覆盖：daily 2020-01-02 至2026-12-17，1m 自2025-09-30、3s 自2026-08-31；是分区存在证据，不是证券级完整性证明。正式 all_equity Listing 起点2022。模拟资金只用于研究；所有实际实验和取证须获得明确 PROD 授权。不可修改配置、数据、源码、注册、服务、资源参数或任务取消，不承担 Trading/PAPER/LIVE 验收。G0 不增加锁、额外过滤/拒绝、自动修复、质量门、调度、监控或长期平台。一次性结果分析对账不进入 Runtime。使用既有 API、发布准入、正式 Result Query 和原生任务机制。

## 已有实证及风险优先级

1. RD-R01 `exp-factor-a817fe3d868c49efb466931f1d26aeed` / `eval-35418f9b03e546609208eb8894f5f273`，2026-04-01～11-13，152个日频观察，746976证券日期组合，9因子、4远期收益定义，37.86秒。任务、成果、评价均可读取；有详细 cross_sections/groups/relative_returns/rank_persistence/stability/factor_incremental 回收。已经验证常见全域、PIT 日行情、组合的 Universe、Factor 到评价及 Result 基础贯通，不代表所有值正确，也不需要为验收重复原运行。
2. RD-V01 `exp-factor-451e2b166223469ca97d6a8aaf52fb55` / `eval-8ae28780c6664887b9e12f9990bef366`：ReaderUnsupportedError: income_statement: ambiguous historical Financial content version；失败21.64秒，未发布。已由实际部署 Reader/Calculation 在2026-04-07首次观察复现，证券5075，报告期2023-06-30，两个回收记录仅 announcement_date 不同（其余88字段在 JSON 中相同，未认证 Parquet 原值完全等价）。实际公告日及 PIT 日期相同、同为 current、无偏好事件。已形成 `rd-v01-engineering-feedback-reproduced.md`（上一轮交付）；不重复报不同问题，不把数据错误或 Reader Bug 当已确认根因。Data 发布组身份与 Reader release date 竞争语义需工程体系调查。修复后原请求复验，另外定向核对 TTM/估值混合坐标，不绕过异常。
3. 原反转/低换手收益发现是经济研究判断，不是工程问题。RD-L01 原研究仍独立保留，未收到提交回执；本次验收不自动重提。原经济研究记录指出 valuation 组合坐标与 observation 单日期/毫秒字段之间潜在风险（`component/factor/definitions/fundamental/ratios.py`、`experiment/_observation.py::_coordinate`）；尚无实际失败证据，需隔离复现。
4. 高优先级：可能成功但时间错位、缺失/零混同、跨域/组合错配、现金及证券/费用归属错误、结果重复消费时变化、选择时泄漏未来收益。其次是明确不支持的业务与生命周期问题，再是实证性能。无证据不升级为缺陷。

## 验收覆盖：以闭环和可核算结果为中心

| 业务闭环 | 代表场景与检验 | 当前证据 / 后续 |
|---|---|---|
| Data/Reader/Calculation | 历史 Listing 与当日合格域、日期/时间可见性、复权/单位、报告版本/事件、跨域参考、NULL/Unknown/Pending、历史批量与单观察等价 | RD-R01、RD-V01；RA-01/02/03；后续财务、事件、动态域跨期和基准引用 |
| Factor/Signal/Universe | 原子与派生、全域归一化与嵌套组合、同义变换、真实事件与持续状态、逻辑资格域 | RA-01/02；后续事件多阶段、混合频率和市场标量 |
| 未来收益/基准/Evaluation | d1/d5/d20、日内分钟/3秒、复权、入退出坐标、等权与独立指数、重叠/缺失、分组/IC/增量/HAC | RD-R01、RA-01/02/03；后续指数、停牌/除权定向取证 |
| Investment/Account/Run/OMS/Broker | 单策略可核算、T+1、交易单位、真实费用、未成交、资本和估值；随后多策略、共享资金/内部匹配、Portfolio Risk/Overlay、正负归属、控制生命周期 | RA-05 单策略；联合账户按前一轮实际授权/事实选证券和触发条件 |
| Simulation fill/recording | reference、completed_bar、opposing_quote；部分、零成交、实际报价、数量和时点；Economic/Detailed 经济等价 | RA-05 reference/zero；后续真实分钟/3秒选小域，控制其余条件；记录模式对照 |
| Comparative/Validation | existing_result/new_evaluation/new_experiment；精确坐标、评价复用、参数 sweep、实际 IS/OOS 选择时间与源成果、部分结果 | RA-04/05/06；后续正式参数轴、失败隔离和 immutable re-evaluation |
| 统计 | factor、signal、economic、investment、execution、comparison、psr、factor_incremental、paired_economic、validation；余下 dsr、pbo、multiple_testing | 第一批10类；隔离源码统计回归20项通过；后续以有充分日期覆盖的实际候选总体为输入，拒绝把短样本的统计数字作经济推断 |
| Result/Task/API/性能 | 原事实与独立评价身份、Query 投影/日期/主体/来源、空与不存在、父子依赖、部分失败可用性、复用避免重复计算、不同规模的计时 | 已有成功/失败，RA-04/05/06；按实际证据检查无额外轮询、取消、重启或资源修改 |

## 第一批现场请求（`acceptance-batch-1.json`）

6个顶层请求；按正式父子任务设计，RA-04最多1个新评价，RA-05 3个账户子任务，RA-06 两窗最多4个 IS + 2个 OOS 子任务，共最多16个任务记录（实际依失败、选择和正式实现）；不自行管理并发。RA-01/02/03、RA-05 和 RA-06 用 RD-R01 resolved_instrument_keys 的前16个真实永久身份 1～16（不是随机代表性样本，也不认证当日有效行情）。该显式域与 all_equity 不同；适合精确对账而非全市场经济结论。若实际观察或成交为空，记覆盖/实际触发不足，按正式事实另选场景，不假定通过。第一批刻意不使用财务以避免相同已知阻塞；不是通过排除财务令全局验收通过。

- **RA-01** 2026-11-02～13 每日盘前，non_st；原始 r1/r5、negate、rank、percentile、自差、等权反号组合。独立重算 r1/r5 的正式价格端点（按相同 positions 及缺失语义）、negative=-r1、自差/反号合成=0（有效配对），rank=平均并列名次、percentile=rank/有效数（按正式域）；检查实际 native/calculation 坐标、unknown、Universe membership。未来 d1/d5、当日收益按 published hfq 端点核算，等权、组/Top-N、IC、Partial Rank IC 以同样有效样本、并列与分母口径复算；常数因子可能无 IC，不应伪装零预测。证据：原 observation/universe、forward_returns/benchmarks、对应实际 evaluation table 名及摘要；对 date/configuration/instrument 投影复核。
- **RA-02** 同一时期、同域：r1>0、r1<=0、NOT/OR/AND、crossing。共同有值时两条件互补、OR真、AND假，Unknown 不作 false；event 只在实际相邻原生位置过零时成立，不把持续条件重复当事件。检查事件 JSON/日期、机会数、观察日/机会/交易日三种权重及收益评价是否与同源因子一致。证据：universe/observations/forward_returns、signal 各表。
- **RA-03** 11-05～06，09:35、11:25、13:05、14:55 的1m MA distance及反号，1m/3s 未来10分钟。检查1m严格下一分钟标签、3s实际下一原生标签、午休按交易时间跨越、尾盘不足10分钟保持缺失（不是零），无入口/出口不补用后续日期；共同观察不强求两个频率价格相同。证据：原生时间与 outcome entry/exit/price、Reader 精确少量区间（需要时）。不是 T+0 可实现账户收益。
- **RA-04** 直接引用 RD-R01 原结果 + 对同一个 run 独立新评价，Comparison exact low_rank/turnover20/d20。源码 `_evaluation.py::coordinate_evaluation` 表明新评价重新读取未来收益/基准但不重算历史 observations；只有相同实际数据时才期待一致。比较源身份、摘要、差异、同一原始 Result、额外 Evaluation 与实际 child，若变化先核对正式数据变更/坐标，不直接判错。无需重跑 R01。
- **RA-05** 同一 explicit 域，11-02～13，3股名额、80%敞口、20万元虚拟资本，复用 `example_basic` 的正式业务作为验收载体，盘前 non_st+低 r1 选择、日开盘 reference 执行、Listing 数量模型、explicit account/OMS/broker 配置、Detailed。三个候选 free（零摩擦）、fee（佣金0.000085、最低5元、印花0.0005、过户0.00001、滑点0.0005）、no_fill（fee + max_fill_quantity=0）。费率为验收假设，非真实券商费率。检查初始权益、实盘无关、BUY/SELL现金变化、成交量×价格及费用、T+1 可卖资源、市场数量、持仓/现金/权益、订单/Allocation/授权来源、账户与 Sleeve/Buffer 归属、未成交关闭与实际持仓未变。零成交不等于没有投资信号，不假定零收益而忽略确有其他权益事件；以实际事实核算。fee/free 行为可因资金约束分叉，差值不全归因于费用。Economic/Execution/Investment/PSR + Comparative/paired_economic 同边界、差异和覆盖。短窗口统计仅用于算术/契约验收。若无有效交易则延后补充触发证据；不宣称实际经济可行性。
- **RA-06** 两个滚动窗：10-12～23 IS / 10-26～30 OOS，10-26～11-06 IS / 11-09～13 OOS，分别在各 IS 最后一天15:00选择。每窗候选1日/5日收益因子，d5远期收益，明确 IC mean maximize 与 tie_priority；不是投资选择建议。对每个已使用 IS forward_return 核查实际 exit/cutoff 可知性和有效样本、Choice 排名依据及绑定配置、OOS 参数/源身份/窗口。每窗 IS 与其 OOS 分离，下一窗 IS 可以包含上窗 OOS 日期。若无可用指标应遵循正式 unavailable/choice 语义，不事后放宽截止日。独立评价应保持原始 Choice，后续再评价取证。

源码检查：`experiment/contracts/{definition,account,comparative,validation}.py`、`experiment/{sampling,_observation,_evaluation,account,validation}.py`、`analysis/research_only/evaluation/{contracts,forward_return,registry}.py`、`analysis/research_only/contracts.py`、`result/query.py`、`api/console/server.py`、`run/research_only/config.py`、`investment/strategy/contracts/business.py`、`component/factor/definitions/derived/{transforms,temporal}.py`、`component/signal/definitions/{logical,factor_threshold,crossing}.py`、Broker/Account config、Registry，及 `test_comparative_experiment.py`、`test_validation_experiment.py`、`test_simulation_economics.py`、`test_research_statistical.py` 等。第一批全部顶层/新增 base 子请求已调用实际源码 parser；Account 显式域及全组内联配置由正式 parser 解析，StrategyParameters 已解析，非真实运行。隔离分析副本 `pytest tests/test_research_statistical.py` 20 passed (0.52s)。Account/market quantity/signal sequence 测试收集因缺 pyarrow 阻塞；不代表 Quant 测试失败或通过。未访问 PROD、未提交此次任务。

## 后续验收设计（依据第一批证据收敛，不先批量投递）

- **时间和数据扩展**：从实际 Listing、真实缺失/停牌、分红/除权、上市板块转换等事实挑选有判别力的证券和日期；复用 RD-R01 原始观察，重新评价子期、改变 horizon、指数基准（实际 key 由 Reader 获取）；比较独立区间与同日期的全范围投影，对完整域 rank 不能拿小域 rank 当作等价。正式 `all_equity` 跨年度/周频的规模和性能可复用 RD-L01 若实际已提交；否则单独提出实验。额外用已存在财务/事件事实复查 TTM、ROE、财务与市场估值复合坐标、公告前后、市场活动和事件序列。RD-V01 已有工程反馈，原样等待修复后重跑；并行场景应明确验证的是别的独立能力，不能把排除冲突证券的结果当修复。
- **联合经济闭环**：短期固定16/更小实际可触发域；两独立 Strategy 使用重合/相反选择，同资金分配，分别比较独立账户与共同账户（不预设总收益可加）；Shared Cash、内部 Matching、实际 market residual、资本释放/配置、Sleeve/Buffer 费用归属；然后用正式 example Portfolio Risk/Overlay 定向触发 budget、net reduction/liquidation、signed exposure、相反授权与实际迟到履约，核算真实归属/市场净额与不可卖约束。选择实际 key、trigger、资本与频率，明确无触发不算验证。现有例子只是载体，不创建注册或改正式配置。先短窗口再扩大；不把复杂例子同时全部打开后只看最终收益。
- **履约与可重复性**：相同经济意图的 reference / completed_bar / opposing_quote，用1m、3s 已覆盖事实及正式字段，逐笔核对价、数量、时间、部分及零成交、涨跌停、收盘、费用率/固定费用、真实授权来源；再比较 Economic vs Detailed（只在相同实际经济条件下）、相同已解析配置重跑与独立评价。在有足够非零实际样本后选择20/50/200万元模拟资金差异，不预设效果。并行任务与数据发布协调只观察现行机制，不主动触发 Data 更新/锁争用。
- **复杂统计与组合**：以实际发布的多个 Account 候选为统一日期/经济边界的统计总体，验证 PSR、DSR、PBO/CSCV、paired、multiple_testing（明确完整 trial/hypothesis family、共同日期、分块/试验数与不适用情况）；用已注册 Comparative sweep 生成两个参数轴的少量合法候选，核对真实展开、源与目标、差值与参数敏感性；验证 Validation 原选择不被独立评价改变，且新 OOS 仅复用被选配置及依赖。必要时有意提交一个契约允许但实际无可用样本的独立对照来验证 unavailable/partial，不为制造故障修改正式数据或取消既有任务。
- **Result/性能**：正式 Query 逐项核实 fields/date/sample/window/subject/authorization 来源、limit 与未发布/不适用/零值区别、Evaluation 失败后的 base 保留；不要凭文件目录代替正式 catalog。通过原任务 timings、coverage、同类规模对比区分 prepare、Reader、Calculation、记录、未来收益、评价、保存及父子等待；不同规模不同复杂度不直接外推，已有 R01 37.86秒仅代表该 workload。若有明显瓶颈，优先从经济需求和真实证据定位，并提出工程反馈而非改并发/缓存/内存参数。只有高价值无法在代表场景覆盖时扩展市场/历史规模；另需批准超出当前授权的资源投入。

## 证据与最终反馈

现场先取 Release/Health/Discovery，提交六项后记录每个实际返回 task/run/evaluation 身份和 HTTP 错误，不自动重试。通过现有 Console 观察完成。根据回执提供一次批量回收命令：正式 GET 任务/成果/评价，递归只回收这批实际关联 children（含已存在 R01），按实际 dataset/table identity 选择 Result Query；首批显式域的 observation/returns 和 Account 主要经济事实可完整获取，RA-04 大域只取比较、摘要、必要局部明细，避免盲目全量。复杂证据 ZIP 经 remote_ops 与 Mac 输出路径交付；分析留本地，不新增正式事实。若数据变化，记录事实，不声称可逐版本回放。

问题反馈按真实关联分为工程缺陷（有契约违背或明确经济错误）、契约/语义待确认、数据事实/环境、现有能力未建设、性能优化、纯经济问题。先报告 RD-V01 已复现问题；新增有充分证据的问题即时交架构 AI。对于未触发/缺数据/无法验证的场景明确列出原因，不以 task SUCCEEDED 替代经济通过、不以 NULL 代替 0、不以没有失败断言正确。最终以一次消费者专项的真实范围、证据、重要性、合理后续建设及未验证项为准，不变成正式 Backlog、治理或长期测试系统。

## 2026-12-21 首批实际验收与第二批安排

首批6根/10子任务全部成功，已完成关键数学、时间、资金及复用事实的独立核算，详见 `BATCH-1-EVIDENCE.md`。现无新增已确认缺陷，RD-V01 既有工程阻塞保留；Listing 数量规则与实际原价待只读取证。下一批 `acceptance-batch-2.json` 四个根请求，覆盖记录模式、部分成交、联合账户与 PortfolioRisk、三种成交代理以及参数 sweep/DSR/PBO/多重检验。Overlay、跨域与事件、共享现金/内部履约等仍需按实际证据选场景。未提交第二批。
