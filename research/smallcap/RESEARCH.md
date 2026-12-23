# 宽域小市值：流动性、风险及经营规模

## 研究定位与证据

- 当前目标为20万元账户的实际经济价值；不以旧12持仓/48候选为默认参数。旧方案冻结为研究对照，不恢复实盘候选。后续容量另行研究。
- RD-SMALLCAP-001/002（历史证据）：沪深非ST、上市满60交易日、2022—2026年11月月频，正式发布版本 `85e8fddb44e9b5ba270f7c1a9017574a9175d021`。两个批次对应季度的 Universe 行完全一致；按交易日、证券永久键连接，59期、285186个成员观察。60日收益成熟56期（2026年8期）；只计算已知收益，不将缺失收益置零。
- 001 Run/Evaluation（2022—2024；2025—2026）：`exp-factor-af9ea8fa5ffe4f549cbd22e45769f923` / `eval-c0ff735f80844b5fa448ddbd2b4cb66a`；`exp-factor-e28e52b352e646589f826e6d2f0853f4` / `eval-5b3c60de6b874f838cde0f97d3328655`。
- 002 Run/Evaluation：`exp-factor-362538f2965645b9aef016c8a713c7fb` / `eval-516e3e00fc0a462998c078b6ea377aeb`；`exp-factor-cdd6431a182d415b9d256c68ed09703f` / `eval-cd3833abfe8d43f69eecf4573e719e84`。以上旧身份仅为历史来源；后续通过下文新版正式身份查询与复用。

## 阶段性认知

- 研究域：每期市值升序平均秩/有效数，ceil(10×百分秩)为市值组；保留第2—4组；各市值组内20日Amihud升序三分组，保留中高组。该域56778个成员观察。Amihud不等于实际订单冲击；长期Amihud不是必要的独立增强，控制短期Amihud后120日Amihud低减高60日毛收益差仅-0.13个百分点且跨年异号。
- 低Beta降低共同敞口，但不能视为收益增强。在上述域按月、市值组、Amihud组对120日Beta三分；低/高组20日毛收益均值0.89%/1.56%，与全研究域等权收益的回归斜率0.765/1.244。使用Beta、20日波动均有效的同一基础域，以2022—2024低Beta组/基础域20日收益标准差比0.83188构造固定现金对照（现金收益0）；2025—2026低Beta组波动4.72%、最差一期-11.21%，现金对照4.42%、-7.93%。低Beta未显示相对简单降低仓位的稳定经济优势。该对照是横截面远期收益缩放，不是连续账户。
- 经营规模/估值值得继续：在上述域同时具有Beta、波动的样本内，先按月、市值组、Amihud组分别形成Beta和波动三分组；再保留正PB及正PS-TTM的观察，在各联合组内将PS-TTM升序平均百分秩三分。每期汇总各档有效收益，等权平均各期。低/中/高PS组60日毛收益4.31%/3.42%/2.81%；低减高年度差约2.25/0.85/1.43/2.12/0.53个百分点，个股跌幅超过20%的月均比例7.93%/11.20%（低/高）。每隔4个月取样的4套序列差均为正，但不属于未使用样本。低PS组中位约298只，次月成员保留比例中位58.5%，不可将资格替换率直接当账户换手率。
- 反例：把Amihud改为市值10%—40%整体域的百分秩、再直接按域内PS排名，不控制Beta和波动，低/高PS组2026年60日毛收益-2.99%/-1.73%。简化方法不能直接继承条件分组证据。PB/PE盈利代理未显示稳定增量；PE、股息率有效覆盖约75%、69%，缺失不等于亏损或不分红。

## 当前取舍

- 003/004/005已完成正式账户模拟；暂停PS残差算法深化及无条件放宽持有资格，不再搜索持有阈值。保留宽域低PS及流动性资格研究；未来优先研究独立选股信息、相对机会价值、共同风险及困境退出。当前承接结束后暂停新研究，等待负责人安排。
- 尚缺行业历史PIT、财务PIT、退市风险及真实交易证据；历史毛收益相互重叠，全部研究期间均已参与经济选择，不属于独立样本外。Beta参考证券键15160的指数别名尚未独立核实。当前无成熟实盘候选，不建立临时成果管理体系。

## 账户证据与持仓经济性

- RD-SMALLCAP-003/004/005共21项成功账户实验，历史发布版本85e8fddb44e9b5ba270f7c1a9017574a9175d021；已由下文新版正式成果承接。20万元独立初始化，20持仓、60候选，日频09:24决策、日收盘参与成交、1%参与上限、锁定方向参与率0、最低佣金5元。宽域市值百分位10%—40%，Amihud在整个宽域而非市值十分组内计算。
- 003残差算法：对PS百分秩按市值、Amihud、Beta、波动及PB百分秩中性化，升序选股。2022—2024/2025/2026账户净收益30.04%/57.85%/-5.70%，不具备相对直接低PS的稳定增量。暂停进一步复杂化。
- 004与003直接低PS组构成实际生效配置严格对照。三个期间累计净收益：低PS+Amihud为97.01%/44.58%/-10.34%；低PS为44.59%/40.88%/-15.49%；市值+Amihud为5.15%/20.41%/-8.37%；市值为-4.89%/20.77%/-10.26%。取消Amihud高低限制仍要求有效观察；市值排序偏向宽域下边界，不代表整个宽域的平均投资收益。
- 2022—2024上述四组费用分别7455.71/2443.94/53473.56/57200.32元，年化双边换手约13.89/4.96/109.45/118.22倍。平均实际敞口81.72%/76.76%/61.99%/59.92%，日均持仓19.4/19.8/14.8/14.3只。资格变化造成的高换手和资金闲置具有重要经济影响，不能将账户差异全部归因于因子预测能力。
- 按卖出当日退出候选且前日仍入选的成交分析，2022—2024低PS+Amihud和市值+Amihud的退出前排名中位数分别为9/6，随后5交易日内重新入选比例原估计50.1%/55.4%；新版复算仅纳入未来完整5交易日的卖出成交，分别50.23%/55.51%（216/430、2071/3731，前期排名中位数仍9/6），相邻日候选保留率93.83%/69.11%。该证据表明单一候选保留缓冲不能充分解决资格变化，尚不能精确归因于具体Universe阶段。
- 困境风险仍未解决。2024年末低PS+Amihud持有5794，陈旧报价182天、账面12024元；不限制Amihud的低PS组同时持有5834和5794，陈旧报价237/182天，合计账面14836元。不能因宽域、低PS或非ST筛选就假定退市风险已消除。
- 005已验证独立买入与持有资格，见下文反证。参考Novy-Marx与Velikov(2016), A Taxonomy of Anomalies and Their Trading Costs, DOI:10.1093/rfs/hhv063；费用节约方法不等于账户盈利方法。

## 补充历史横截面认知（001/002）

- 最小市值0—10%、10%—20%分别按月在各市值组内对20日平均成交额三分，低减高成交额组60日毛收益差在2022—2026均为正，前者约0.45/1.47/1.54/3.80/2.38、后者约2.94/1.60/1.41/3.65/2.14个百分点。高Amihud相对低Amihud组约+2.64个百分点，控制成交额及波动后约+1.99；控制Amihud后低成交额优势降至约+0.38。Amihud与成交额存在数学关系，不足以识别风险补偿、关注度错价或真实订单冲击。应研究可兑现的收益而非追求最差流动性。
- 市值10%—40%各十分组内中高Amihud的宽域平均60日毛收益约3.40%，最差一期-21.69%；与全域60日收益相关约0.98。排除各市值/Amihud组最高波动三分之一后，2022—2026个股60日跌幅超过20%的月均比例均下降，但年度收益改善不一致。风险资格不是无条件的收益因子。持仓分散及现金配置须分别研究。
- 经营规模残差探索：在合格宽域内对PS升序百分秩，以同截面市值、Amihud、120日Beta、20日波动及PB百分秩作解释变量，中性化残差升序。历史按可由正式组件表达的整体宽域Amihud筛选复算，前三分之一残差/直接低PS相对基础域60日毛超额约0.84%/0.56%，前60约0.76%/0.52%，但前60次月保留率中位60%/70%。003账户未证实稳定增量，不能仅凭预测指标选择残差算法。低PS在相似市值下反映较大营业收入，不代表盈利或质量；参照 `research/valuation/RESEARCH.md`，等待真实财务及行业历史PIT证据。
- 以上为承接前探索性统计，输入事实已由新版完整承接；本次未逐项重新计算全部派生统计，不是新的独立验证。原冻结方案、RD-009及其历史比较由 `research/price-pressure/RESEARCH.md` 主责承接，不复制其成果或假定其旧身份可持续消费。

## RD-SMALLCAP-005：独立买入与持有资格的反证

- 与003相同资金、成交与基础资格；两组买入域均为003原资格域与持有资格域交集，持有域取消Amihud高低限制但仍要求有效观察、保留原其他资格，加入宽域内PS升序百分位不超过1/3。买入仍取PS最低60只、目标20只。strict卖出依据main未入选；patient使用独立hold Selection all，退出持有域才卖出。两组实际每日main候选逐日完全相同（726/238/214日），也与003直接低PS实际候选相同；设计仍不同，保留独立对照。

| 期间 | strict净收益/回撤 | patient净收益/回撤 | strict/patient费用（元） | strict/patient累计双边换手 |
|---|---:|---:|---:|---:|
| 2022—2024 | 97.01%/31.00% | 52.05%/26.99% | 7455.71/1871.89 | 40.00/10.84 |
| 2025 | 44.58%/6.73% | 43.83%/6.56% | 2791.65/1135.43 | 15.90/6.72 |
| 2026 | -10.34%/21.49% | -20.63%/29.43% | 2190.15/1040.30 | 13.25/6.49 |

- 新版复算patient三期平均日末股票持仓中不属于当日main的数量5.91/3.23/4.85只，相应股票市值比例31.09%/16.97%/26.06%；strict约0.18/0/0.08只。三年patient相对strict节费5583.82元，但最终净资产少约89920元；平均账户敞口75.39%对81.72%。差异既含机会配置、现金、风险暴露及持仓收益，不能作为纯机会成本的因果估计。延续持有并非独立收益机制；与 `research/holding/RESEARCH.md` 的RD-HOLDING-004相互印证，不证明每次换仓有利。
- 003六项新版成交容量复算，按证券日总成交股数/当日市场成交股数，最大0.3561%，只代表已有成交样本在收盘参与模型下的容量占用。2024末5794仍无新报价；宽域低PS并不消除困境风险。结合 `research/execution/RESEARCH.md`：有市场成交量不等于允许方向有容量，授权、成交、账面价值及可再配置资金须区分。未来可研究风险退出、机会替换及资本减配的独立经济性；本次不提交新实验。

## 2026-12-23 新版正式成果与承接依据

- Ubuntu Research PROD，Git HEAD `f861b98e95695923d6259b64e73287b377841370`，北京时间2026-12-22 23:34发布；下表取自2026-12-23 00:13提交的首批实际任务、Result及Evaluation回执，23项全部成功，每项一个Evaluation（Task ID=Run ID）。不消费08:48—08:49重复批次。旧25个Run中001/002四项合并为两个同期间21因子实验；003/004/005全部21项逐项复跑，不改经济参数。冻结小市值、原holding、通用execution由其主责承接。
- 新版因子配置、研究域、月频、5/20/60日收盘到收盘（后复权）及outcome_as_of_ms=1796054399000保留，合并原两批配置及评价关系。按日期、观察时刻、永久证券键、因子/收益名比较，除sample_id外，620816个Universe键、5988906个Observation键、1711116个Forward Return键全部匹配，无旧独有、新独有或变化字段；共同Universe、远期收益计数重复比较。原001/002独立研究输入可用新版正式查询恢复，不要求保留旧Result。
- 21项Account实际simulation配置除Strategy Definition由example_basic变为exploratory_strategy_sync_selection外一致；全部Evaluation.metrics逐项相等（非整个身份/摘要对象相等）。重点旧新账户380组查询、597241条记录均可用，252组原始行完全相同，128组排除sequence、fill_id、order_id、trade_request_id后经济字段及行序一致；包括005全对照、003三年低PS及004三年市值+Amihud。未逐笔比较所有其余历史账户，保留其复现的评价及新版可查询事实，不以未比较推断逐字节一致。
- 实际研究配置由下表Result.definition/simulation直接取得，不依赖Mac临时ZIP或历史请求文件。21项Account均为内联rd_sc003实例、Strategy Definition `exploratory_strategy_sync_selection`，20万初始现金、95%目标敞口、5%现金缓冲、目标持仓20、每日最多净买/卖各20、60候选，正常执行、不合单，instrument_listing数量模型、100股买入单位配置，日收盘参与1%、锁定方向0；固定佣金0.000085（最低5元）、印花税0.0005、过户费0.00001、无历史费率分段。09:24同步Selection，未入选平仓、入选补足持仓。具体Universe/Selection/持有差异及所有参数以实际Result为准。三个账户期独立初始化：2022-01-04—2024-12-31、2025-01-09—12-31、2026-01-12—11-30。
- 全部新版Result.parent_run_id为空，source_run_ids/source_evaluation_ids为空；Account historical_configurations为空，original_request不含configuration_run_id；Evaluation来源为空。旧身份仅历史出处，不是执行或结果消费依赖。无须留存本专项旧25个Run以维持当前结论或继续研究；清退仍由负责人授权、正式体系核实跨消费者及实际资产，不能据本记录执行删除。新版并非新的样本外验证或真实交易证据。

### 正式身份（新版长期消费；旧版仅历史来源）

| 研究 | 新Run/Task ID | 新Evaluation ID | 历史Run ID（仅出处） | 历史Evaluation ID（仅出处） |
|---|---|---|---|---|
| 003-2022-2024-raw_ps | `account-exp-87d0b877a7da427c9adf1d3de7215127` | `eval-63dc0ee7c8d24231a4400f647e89216e` | `exp-account-abb4e734ee834b0f9301468232838b74` | `eval-b2e33e51b6b8467ea3d1f0dc2717d12d` |
| 003-2022-2024-residual | `account-exp-92b9e5b71b6f4a0986ec57e0903d3fe0` | `eval-bd82777b9497426fabae55fbf1d0c617` | `exp-account-2f1d0c7483444b4ab4afb71a79d93b41` | `eval-34beea8b01a840ad8b514d4c8dfa8472` |
| 003-2025-raw_ps | `account-exp-b0cd6d3a64d348f5b8976fb81e16dd56` | `eval-8d8536fa3c314dcea47372e2e3c46e76` | `exp-account-df5eef52e3eb48f7a4f43944f3ed94a7` | `eval-45c8b3bed3df4d41a515c462c94c5fe5` |
| 003-2025-residual | `account-exp-bd9ae3de35b248bc9bcc04dcd2c89eef` | `eval-b1f4eae849b7479f9524a096b246b1f4` | `exp-account-8fc0735fe96a4226b0de323bf6e7eab3` | `eval-1263ae991cb0496281904738aabb3c33` |
| 003-2026-raw_ps | `account-exp-47a321b3962440cfa2499e6aa7f7a427` | `eval-42fa3a1d86964aacb27541be5f5a6d6d` | `exp-account-f1a0aa5553c24545b6f8ec00d81a2ed3` | `eval-e143399549b0417b8850040d9704ee53` |
| 003-2026-residual | `account-exp-297a400a8c7542249818f6c691087516` | `eval-9911c102fe4e40c5a0349518ac2ee454` | `exp-account-b142760912594ed4be51a862eed5bd5c` | `eval-90626f1de1d04428881244bd3643f64e` |
| 004-2022-2024-ps_all_liquidity | `account-exp-3625daa12535479c9ce61484d1bf4166` | `eval-b5d952c5c14d49629d16ef52fe452913` | `exp-account-a49b5d6b5d804cd884b0318729707c63` | `eval-62a00c7058244b20ae2cb7d6c18fa195` |
| 004-2022-2024-size_all_liquidity | `account-exp-6097a379108a48969787a2fe52d14452` | `eval-68a4019d8eb7424d9818af6a92f76cdd` | `exp-account-ac901f4f440d47e1a991a8bcaed312a6` | `eval-d83bfafb09c1425398ec42b2c08a9323` |
| 004-2022-2024-size_filtered_liquidity | `account-exp-e1d5ccda28ab45a9878cf89494d927d5` | `eval-7f9d2d9c98a84419bb4fb9937fa45986` | `exp-account-d8e9660817c74e7fbbddb22e73d7fc47` | `eval-3bb378911c29415da9de72bab452b8e6` |
| 004-2025-ps_all_liquidity | `account-exp-7fbd9e0211244f0586d8887ca5d550e7` | `eval-b53ed48f0e7b4e4b80e20799792c3cf4` | `exp-account-d5262b8268544dd18b4cef6d5af8e52e` | `eval-36dc16d56f7b4f08a848d440fb523ce2` |
| 004-2025-size_all_liquidity | `account-exp-06800fdbc1404e248a9938fba16ad012` | `eval-5ceaeb14d2ac414c813ee6afc6d0c02a` | `exp-account-e2b31eab60ee43ef90a06c0244e45e0c` | `eval-5addece65ecd421fbda6199bd7e09667` |
| 004-2025-size_filtered_liquidity | `account-exp-77bbba5cfca542638f214b3a9fb7f74d` | `eval-7f75c50870db4e57bea2964f0b4da522` | `exp-account-12f30cda29d4440297e3e35934a2d703` | `eval-79ffddacc887442da39abdd018bd687f` |
| 004-2026-ps_all_liquidity | `account-exp-98f7f5eb58ee4f4ab1e6b44238546af9` | `eval-28bb2b4a1b604228ac65b1d5c3fbd9de` | `exp-account-619dcd81e7574c4886c54ab4700198aa` | `eval-c684c632ebc64a419fb52e8806cbab84` |
| 004-2026-size_all_liquidity | `account-exp-79075ba2f73c4b73b6792c5781e1579c` | `eval-48483a81c43b4a209f97adcd62c1bfc3` | `exp-account-52a66731f46e4c139a477876c9146657` | `eval-2b562610b18b40af85e3da62ff6050f0` |
| 004-2026-size_filtered_liquidity | `account-exp-89b46cfcb7114182b5eaa3372c2347d9` | `eval-ca663b28d0b04d759913101337f4f69c` | `exp-account-99e0aca3cbb7494aba91c0438634acc2` | `eval-b03a0da390aa4157b2995db421c6f533` |
| 005-2022-2024-patient | `account-exp-422a45a851354d40b6f1b08e5e772002` | `eval-5cd464f9b83341e9b7a3939501ff45b1` | `exp-account-e43bb4d275d5438a81a391c2462e7b56` | `eval-d3191bef4e1e40b0934e49433a710928` |
| 005-2022-2024-strict | `account-exp-b53a7a877a92404ca75d1780eb5823c4` | `eval-a9d647f394604a62aa6afac23418ff46` | `exp-account-ae272d0f61fc44b1988c726bdd2365b2` | `eval-b2422df403914012931adb527d820592` |
| 005-2025-patient | `account-exp-391720b866884369b21d88ac300d382d` | `eval-0f4ffa20d94f46679cba1d7e3d3dbdbf` | `exp-account-eeacb41d143d4786b1621845f1f0865c` | `eval-239568a6b5244ea697c31b892231f69d` |
| 005-2025-strict | `account-exp-8ee6c7ba88a64453889bbb95103d92e6` | `eval-8c19502302e84da4bfb7e8f9a66fab75` | `exp-account-7d3a6673f0db44fb8791f990dbd196df` | `eval-5b071cd7cdf5437aa3dd91314f2514d7` |
| 005-2026-patient | `account-exp-fb79211e1aca47bc87270cdf01feecfb` | `eval-96709f0a556a419dbc515a61f3045406` | `exp-account-a5d1078d996742acba6d34fb3c759c40` | `eval-6f4740084fb84ee3baaf4a887004439e` |
| 005-2026-strict | `account-exp-28c19ca65c004dcca0b159689e3e4f8e` | `eval-0f129316d328470eb9a1e57965b43aa7` | `exp-account-1989ddd72c964f99bb087653394cfd7d` | `eval-e8a51ccee3ef439d9c11d1e49c52970b` |
| factor-2022-2024 | `factor-exp-7833e5107488452a830d3fe2a8b73ffa` | `eval-21ae485de52b4b64ae34160a2ae7e685` | `exp-factor-af9ea8fa5ffe4f549cbd22e45769f923`; `exp-factor-362538f2965645b9aef016c8a713c7fb` | `eval-c0ff735f80844b5fa448ddbd2b4cb66a`; `eval-516e3e00fc0a462998c078b6ea377aeb` |
| factor-2025-2026 | `factor-exp-b61bf9b6207b482fbb8602e4985ea42a` | `eval-61cfc08129e04880a7516c5162ae799c` | `exp-factor-e28e52b352e646589f826e6d2f0853f4`; `exp-factor-cdd6431a182d415b9d256c68ed09703f` | `eval-5b3c60de6b874f838cde0f97d3328655`; `eval-cd3833abfe8d43f69eecf4573e719e84` |
