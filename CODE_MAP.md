# InvestmentResearch — 治理与工程导航

> 面向负责人及治理维护者的全局地图；不替代共同治理、角色治理、工具源码或 Quant 正式契约。日常经济研究按自身入口消费实际相关资料，不要求阅读本地图。

## 1. 共同与专属治理

| 位置 | 主责与消费者 |
|---|---|
| [RESEARCH_WORK.md](RESEARCH_WORK.md) | 共同经济研发治理；经济判断、持续研发、投资主体与长期经济知识，各研究者独立承担完整研究职责。 |
| [RESEARCH_EXECUTION.md](RESEARCH_EXECUTION.md) | 共同研究技术执行治理；Quant 消费与授权、实际研究执行、证据消费和资源效率，服务于经济研发。 |
| [AGENTS.md](AGENTS.md) | Codex RD 角色入口及实际资料消费导航。 |
| [chatgpt-rd/RESEARCH_DESK_INSTRUCTIONS.md](chatgpt-rd/RESEARCH_DESK_INSTRUCTIONS.md) | ChatGPT RD 的 Project Instructions 维护原文；由负责人手动同步到 Project。 |
| [chatgpt-rd/RESEARCH_DELIVERY.md](chatgpt-rd/RESEARCH_DELIVERY.md) | ChatGPT RD 的现场操作交付、证据回传、资产 Patch 与本 Project 分叉方式。 |
| [chatgpt-rd/RESEARCH_RESUME.md](chatgpt-rd/RESEARCH_RESUME.md) | ChatGPT RD 本 Project 跨对话续接。 |
| [codex-rd/RESEARCH_DELIVERY.md](codex-rd/RESEARCH_DELIVERY.md) | Codex RD 长程无人值守、原生执行与上下文接续、工作区及 Git 交付。 |

两份共同治理各有唯一主责，不构成工作阶段。两端独立研究，不以另一端作为执行或接续依赖；共同治理不承载某一端的专属执行方式。跨角色安排由负责人决定。

## 2. 工具与资产

| 位置 | 主责与消费者 |
|---|---|
| [.agents/skills/rd-research-io/SKILL.md](.agents/skills/rd-research-io/SKILL.md) | Codex 原生 Skill，专属使用说明。 |
| [.agents/skills/rd-research-io/scripts/research_io.py](.agents/skills/rd-research-io/scripts/research_io.py) | Research IO 唯一维护源码，两端均可复用；各自的使用方式见各自 DELIVERY，具体工具行为以源码为准。物理位置不改变共享归属。 |
| [shared/RESEARCH_MAP.md](shared/RESEARCH_MAP.md) | 共同研究导航；定位长期认知、专项研究和可复用方法。 |
| [shared/RESEARCH_MEMORY.md](shared/RESEARCH_MEMORY.md) | 跨方向长期经济认知。 |
| [shared/research/](shared/research/) | 专项长期知识、候选方法、必要正式成果引用及有价值的经济需求；由研究者按 RESEARCH_WORK 维护。 |
| [scripts/pack_research.sh](scripts/pack_research.sh) | 负责人生成角色资料包的实际实现。 |
| [scripts/sync_quant.sh](scripts/sync_quant.sh) | 负责人准备 Codex RD 工作区：同步 Quant 只读源码参考、提交并推送 Mac 的 InvestmentResearch 全部 Git 变更，再更新 Ubuntu Git 工作区；不部署 Quant。 |

Quant 是正式数据、配置、Run、Evaluation、Lineage 与业务契约的权威；临时证据、日志、派生统计和续接材料按各角色治理保存在仓库外。

## 3. 资料消费路径

- ChatGPT RD：`--chatgpt` 包包含 `RESEARCH_WORK.md`、`RESEARCH_EXECUTION.md`、`chatgpt-rd/`、`shared/` 及共享 `research_io.py`，不包含本地图、Codex 入口、专属治理及 `SKILL.md`；Quant 包单独提供。
- Codex RD：Git 工作区使用 Non-cone Sparse Checkout，正常检出 `/AGENTS.md`、`/RESEARCH_WORK.md`、`/RESEARCH_EXECUTION.md`、`/codex-rd/`、`/shared/`、`/.agents/skills/rd-research-io/`，不检出本地图、ChatGPT RD 专属治理及管理脚本。检出范围不是 Git 权限隔离；Quant 只读参考由负责人同步，实际执行方式见自身 DELIVERY。
- 辅助维护：`--assist` 包提供完整仓库资料（排除 `.git`），用于全局治理分析；不等同于实时 Git 状态、Project 设置或实际运行环境。

## 4. 研究工作环境

本节记录 InvestmentResearch 特有的稳定环境事实和全局操作关系，供负责人及治理维护者使用，不是运行配置或操作授权。Quant 共用机器、解释器、业务 Runtime/Data Root 以 Quant 的 `environments/MACHINES.md`、`environments/ENVIRONMENTS.md` 及负责人当前事实为准；不另建一套 Quant 环境权威。

| 环境 | 职责与实际入口 |
|---|---|
| Mac（`Jim-MacBook`） | 负责人管理中心；InvestmentResearch Git 位于 `~/xx/investment-research/`。研究 ZIP 与证据位于 `~/xx/quant_course/research-output-temp/`，下载交付物使用 `~/Downloads/`。直接粘贴命令须适配交互式 zsh。 |
| Ubuntu（`research-server-1`） | Mac 经 `ssh research1` 使用 `research` 用户执行远程取证，经 `ssh research1-codex` 连接独立 `codex-rd` 工作区；实际权限及执行方式见各自 DELIVERY。 |
| ChatGPT RD | 负责人在 Mac 代执行，按需经 `research1`、SCP 与 Ubuntu `/srv/quant_remote_ops/` 完成取证及回收；详见 [操作与交付](chatgpt-rd/RESEARCH_DELIVERY.md)。 |
| Codex RD | Mac 客户端连接 Ubuntu 远程工作区；`/srv/investment-research/` 下的 `investment-research/` 为 Git 工作区，`quant-reference/` 为只读 Quant 源码参考，`research-env/bin/python` 为研究解释器，`research-temp/` 为仓库外临时研究目录；详见 [自主执行与交付](codex-rd/RESEARCH_DELIVERY.md)。 |
| Research API | 两端 Research IO 均从 Ubuntu 使用 `http://127.0.0.1:8374/api`，正式服务与业务数据仍归 Quant；接口以共享工具源码和正式契约为准，运行状态以现场为准。 |

- Mac 与 Ubuntu 使用同一 GitHub 仓库 `Adan-J/investment-research` 的 `main`；负责人用 `rdgptzip`、`assistzip` 生成相应资料包，负责人通过 `scripts/sync_quant.sh` 同步 Codex RD 的 Quant 参考源码，提交并推送 Mac 的 InvestmentResearch 全部 Git 变更（无新变更时仍推送已有提交），推送成功后由 Ubuntu 快进更新 Git 工作区；既有 Research PROD rollout 末尾也调用该入口，因此同样执行上述 Git 操作，脚本本身不部署 Quant。
- 网络：Mac 到 Ubuntu 的 SSH、Ubuntu 到模型服务和 GitHub 的外部网络、Ubuntu 到本机 Research API 是不同链路；各自可用性独立判断。网络由负责人管理，不由研究者擅自调整。
- 代理（2026-12-25 现场事实及负责人说明）：Mac 使用 Clash Verge，已见 TUN 与 Fake-IP 解析，系统 PAC 为 `http://127.0.0.1:33331/commands/pac`，本机 HTTP 代理 `127.0.0.1:7897` 已实测可用。Ubuntu 使用独立 Mihomo 系统服务，由 `research` 用户经 `research1` 管理；`mihomo.service` 以 root 运行且已启用开机启动，程序 `/usr/local/bin/mihomo`，配置目录 `/etc/mihomo/`，本地 HTTP 代理 `127.0.0.1:7897`。透明代理使用 `mihomo-tun` 与 IPv4 路由表 `2022`，`codex-rd` 无需单独代理或依赖 Mac 转发。2026-12-25 现场已验证该用户通过 TUN 访问 ChatGPT、OpenAI API 和 GitHub。若外网超时，负责人可对照显式代理与 TUN 连通性、`ip -4 rule show` 及 `ip -4 route get`；确需恢复时由负责人管理现有 `mihomo.service`（当次 `sudo systemctl restart mihomo` 后恢复）。重启影响全机代理连接，非研究者日常操作。上述配置不等于实时连通，不记录临时 Fake-IP、诊断日志、代理订阅或凭据。

- Codex 原生资源配置（2026-12-25 已验证）：Ubuntu `codex-rd` 的程序为 `~/.local/bin/codex`（当时实测 CLI 0.180.0），用户级配置为 `~/.codex/config.toml`。`model_post_turn_compact_threshold_percent = 35`，`model_auto_compact_token_limit` 保持默认；已观察到研究结束边界自动压缩及压缩后正常接续研究。35 为当前使用配置，并非研究规模上限或已证明的最优阈值；实际触发以原生上下文计数为准。配置由负责人维护，不在仓库复制配置或要求研究者手动压缩。原生会话日志位于 `~/.codex/sessions/`，按需用于资源专项取证，不进入 Git。

## 5. 维护边界

- 本地图由负责人及获授权的治理维护者维护。涉及关键职责、工具归属、入口、目录、资料消费及环境关系的已授权变更时，先阅读现有地图与主责原文、源码，再随实际变更同步更新受影响的导航并清退失效条目；交付前核对实际文件、职责与消费者，不将维护遗留给其他角色。导航未变化时保持原样。
- 环境章节只记录负责人确认的稳定事实，配置或路径变化时根据真实回执更新，涉及角色执行入口时核对主责 DELIVERY；不复制 Quant 共用环境规范、具体工具契约，不保存凭据或实时故障记录，也不把候选方案写成现状。
- 研究者正常维护共同研究资产及 `shared/RESEARCH_MAP.md`，不顺手修改本地图或角色治理；本地图不重复登记研究专题。具体规则在主责文件维护，不新增自动生成、同步、校验或审批机制。
