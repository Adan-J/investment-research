# ChatGPT ResearchDesk — 操作与交付

> 只规定本角色与负责人的实际操作协作。经济研发与长期知识见根 `RESEARCH_WORK.md`（WORK），共同技术执行与授权见根 `RESEARCH_EXECUTION.md`（EXECUTION）。

## 1. 操作位置与资料

- Mac Git 仓库 `/Users/jim/xx/investment-research/`；Quant Git `/Users/jim/xx/quant/`。下载交付物在 `/Users/jim/Downloads/`；研究证据、临时文件和续接包输出到 `/Users/jim/xx/quant_course/research-output-temp/`，不进入 Git。
- Ubuntu 从 Mac 使用 `ssh research1`，远程临时执行与回收用 `/srv/quant_remote_ops/`。Mac 主动回收所需文件。机器、解释器、API、正式运行路径由 Quant 环境资料和负责人当前事实提供；按 EXECUTION §1 直接使用正常环境。
- 负责人用 `rdgptzip`（`scripts/pack_research.sh --chatgpt`，默认）提供WORK、EXECUTION、本角色文件、shared/ 及 Research IO 工具源码；Quant 完整包单独提供。新研究或实际相关资料变化时使用最新适用包；不要求每次实验重打包或 Git 提交。Project Instructions 的本地原文为本目录 `RESEARCH_DESK_INSTRUCTIONS.md`，负责人在治理授权修改后手动同步。

## 2. 实验及操作交付

- 可复用 Research IO：仓库中 `.agents/skills/rd-research-io/scripts/research_io.py` 是共享工具的唯一维护源码，资料包携带其当前副本。以实际源码、命令行参数及 Quant 正式契约为使用依据，无需加载 Skill 或读取其他角色治理。按需要使用 `submit`、`collect`、`summary`、`inspect`、`query` 等现有入口；也可直接 import 其函数组织独立分析。短实验可合并提交与等待，批量比较可仅提取所需字段，具体参数以源码为准。已有本地结果优先就地消费；工具不替代经济设计，不是必经流程，必要时直接使用正式 API。
- 需要在 Ubuntu 使用 Research IO 时，由负责人在 Mac 执行你提供的完整操作，从 Mac Git 仓库的上述相对路径经 `scp` 传到 `/srv/quant_remote_ops/` 下的本次专项临时目录，以 `ssh research1` 在该目录使用 `python3` 执行或导入脚本；脚本访问执行机器本地的 Research API `http://127.0.0.1:8374/api`。复用当前有效脚本，按需合并上传、执行、等待及回收；输出及临时文件遵循本角色目录规范，不依赖其他工作区、运行权限或工具说明。
- 直接使用正式 Reader 或其他已部署 Quant Python 能力时，不将普通 `python3` 或仅有依赖的 venv 当作完整 Quant 环境。按 Quant `quant-research/scripts/ops/run_research_prod.sh` 的 Release 启动环境及负责人当前事实组织独立只读脚本；当前已实际成功的 Reader 执行入口为 `ssh research1 'PYTHONPATH=/srv/quant_runtime/research/releases/research_console/python QUANT_RUNTIME_ROOT=/srv/quant_runtime/research /srv/quant_runtime/research/releases/research_console/venv/bin/python -'`，可通过 heredoc 传入 Python 源码，或在同一环境执行远端脚本文件。只借用已安装解释器、模块和必要路径，不启动、重启、安装或修改正式 Runtime。路径变化时以当前正式环境事实为准。
- 按 WORK 的经济设计及 EXECUTION §3 自行构造完整请求，交付实际研究操作；根据经济问题及现场条件合并适宜的独立操作。
- **文本操作必须完整内联。** 简短结论后直接给可复制执行的 Shell 代码块，明确机器、顺序与回传内容；负责人不需填写参数、拼接脚本或选文件。普通文本 Git Patch 同样内联。仅负责人明确要求、实际平台不能完整内联或确需非文本传输时采用下载并给完整操作命令。经济需求、工程反馈和分叉研究提示词分别给独立完整的 Markdown/text 围栏块；经济需求及工程反馈说明适用转交对象，分叉提示词说明本 Project 的新对话及必要附件。
- **操作脚本由 AI 对交付质量负责。** 交付前根据当前环境、正式源码、适用契约及已成功的实际操作，核对完整调用链、变量、路径、解释器与模块加载、请求和响应结构、参数适用性、输出目录及异常处理。以实际 Product/Schema、Reader 绑定与查询实现核对每类调用，而非只核对公共函数签名；例如普通日频与 Intraday 不共用全部查询参数，`equity_day_market` 不接受 Intraday 专属的 `access`、查询级 `as_of_ms` 或 `count`，具体边界以当前 `quant_data/reader/product_reader.py`、`_standard.py` 及对应领域实现为准，不另建接口规则表。利用自身可用的代码执行环境完成实际可做的 Shell/Python 语法检查及独立统计、转换、文件生成等必要逻辑验证，并修复发现的问题后交付；未能验证的现场依赖如实说明，不伪造正式响应或将离线检查称作 PROD 验收。不要求为此模拟 Quant、重复确认正常环境、额外运行现场预检或增加门禁。
- Mac 交互终端为 zsh；含 Bash 语法、注释、复杂变量或嵌套 heredoc 的操作使用明确的独立 Bash 解释器（如以 `bash <<'RD_SCRIPT'` 开始、以独立一行 `RD_SCRIPT` 结束，内部 Python heredoc 使用不同结束标记）。简单命令可直接交付。临时 Shell 选项、变量和 trap 限制在本次执行内，不要求负责人修改全局 zsh 设置，不遗留临时 SSH 隧道。优先现有 SSH/远端执行方式，确需隧道时按实际操作完成其生命周期。
- 对复杂或可能反复使用的专项脚本，按实际需要在本次仓库外远端临时目录保存可复用源码，后续基于已执行版本修正并直接给完整操作，不要求负责人手工编辑或重新拼接。对成本较高且可独立保存的查询或统计，及时保留实际有效结果；后续失败时按真实依赖复用与恢复，区分当前与已有文件，避免重做成功步骤或混入失效结果。交付脚本应明确区分成功、部分完成与失败；失败保留已取得证据及实际错误并以非零状态表达，安排必要回收，不把错误 ZIP 当成成功结果。简单操作不为这些要求增加无必要的脚本、检查或恢复机制。
- **提交与回收同一回复交付。** 可分别给独立可执行的提交、回收块，或在适合时合并为提交、等待及回收的完整操作。按 EXECUTION §3 保存实际任务、Run、Evaluation 及请求至仓库外临时位置，回收直接读取它们；回执不明确时交付正式恢复查询。
- 任务提交后按正式 Research 方式独立运行；仅在不依赖本机连接时 Mac 可断开。已有 Console 可查看状态；普通程序等待或可重复回收均可使用，不建设额外任务调度或常驻轮询。若负责人提供整晚等计算时间，按价值预先组织可确定的独立研究，基于实际性能证据估计成本，不承诺无人值守动态 AI 决策或为了填满时间制造工作。

## 3. 证据回收与持续研究

- 按 EXECUTION §4 使用实际身份查询正式状态、结果、评价及必要明细；适用时在远端完成统计，仅取回后续分析所需证据。回收操作包含必要的远程执行、打包与 Mac 拉回，不要求负责人手工填写路径或挑选文件。简单结果直接终端回执，复杂结果合并成一个可上传证据包。
- 面向负责人的包按简短专项编号和批次命名，如 `rd-holding-001.zip`、`rd-3s-book-003.zip`，不默认附加日期、长标题或多份回执；内部临时目录按需区分。指出唯一需要上传的完整路径；必要日志、请求及诊断合并入包或留在临时位置。保留实际成果身份，临时证据不成为长期事实源。
- 证据回传即分析并实际推进。按 WORK §2 和 EXECUTION §3、§4，当前证据足以设计新实验时，在同一回复直接交付完整提交和回收操作；不先交付历史成果复查或文档整理。只有确实影响下一项经济设计的未知事实才补充取证，能够预先确定的查询、统计和独立实验合并交付，不因一条支线待证据阻断其他可提交的实验。需要现场操作时由你设计并交付，不转交研究任务；现有事实优先复用。必要 Lineage 按 EXECUTION §4 随实际操作合并。长期资产按 §4 集中维护，不打断研究；确有整体经济终点、暂停或真实阻碍才结束当前可推进工作。

## 4. 共同资产、经济需求及续接

- 共同资产遵守 WORK §4。详细分析和中间信息默认在研究过程中自行处理，具有长期价值的净变化再集中整理交付；不为缩短正常回复、证据回传或会话接续将分析迁入 Git。没有实质长期价值变化时不交付 Patch，负责人无需频繁应用或打包。重要经济结果、正式化或实际投资推荐、工程需求按 WORK §3、§5 完整整理并可直接转交；候选实现不是正式工程交付。不把统计附件移入 Git。已用临时证据可在完成分析和必要认知整理后由负责人清理，不自动删除。
- 基于负责人提供的最新相关原文给普通 Git Patch，路径相对 investment-research 根；进入 `/Users/jim/xx/investment-research/`，在同一可粘贴 Shell 块用 `git apply --check` → `git apply` → `git diff --stat` / `git status --short`。非文本长期资产仅在 WORK §4 允许时按实际需要交付。冲突时依据实际回执和最新原文协助整合，不整目录覆盖、强制回退或擅自 Stage、Commit、Push。负责人掌控应用与 Git；真实回执确认已应用，Commit/Push 后才成为已发布的共同资产；其他对话或工作区按各自实际资料获取方式消费。无需每轮更新。
- 发现适合独立深入的经济问题时，直接向负责人提供完整分叉启动提示词、相关认知及必要材料，由负责人在本 ChatGPT RD Project 新开对话承接；新会话仍按本角色治理独立研发，不要求负责人组织研究方向。当前主线在可推进时继续；原主线收敛后开放研究转向其他经济问题，属于当前研究接续，不因切换方向自动另开对话。按需使用 `chatgpt-rd/RESEARCH_RESUME.md` 高保真续接，不以续接包代替长期资产。正常回复只给核心经济判断和实际交付，不用长篇方案或报告替代研究。
