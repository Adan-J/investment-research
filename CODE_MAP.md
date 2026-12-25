# InvestmentResearch — 治理与工程导航

> 面向负责人及治理维护者的全局地图；不替代共同治理、角色治理、工具源码或 Quant 正式契约。日常经济研究按自身入口消费实际相关资料，不要求阅读本地图。

## 1. 共同与专属治理

| 位置 | 主责与消费者 |
|---|---|
| [RESEARCH_WORK.md](RESEARCH_WORK.md) | 唯一共同经济研发治理；各研究者独立承担完整研究职责。 |
| [AGENTS.md](AGENTS.md) | Codex RD 角色入口及实际资料消费导航。 |
| [chatgpt-rd/RESEARCH_DESK_INSTRUCTIONS.md](chatgpt-rd/RESEARCH_DESK_INSTRUCTIONS.md) | ChatGPT RD 的 Project Instructions 维护原文；由负责人手动同步到 Project。 |
| [chatgpt-rd/RESEARCH_DELIVERY.md](chatgpt-rd/RESEARCH_DELIVERY.md) | ChatGPT RD 的现场操作交付、证据回传、资产 Patch 与本 Project 分叉方式。 |
| [chatgpt-rd/RESEARCH_RESUME.md](chatgpt-rd/RESEARCH_RESUME.md) | ChatGPT RD 本 Project 跨对话续接。 |
| [codex-rd/RESEARCH_DELIVERY.md](codex-rd/RESEARCH_DELIVERY.md) | Codex RD 自主直接执行、资源消费、工作区及 Git 交付。 |

两端独立研究，不以另一端作为执行或接续依赖；共同治理不承载某一端的专属执行方式。跨角色安排由负责人决定。

## 2. 工具与资产

| 位置 | 主责与消费者 |
|---|---|
| [.agents/skills/rd-research-io/SKILL.md](.agents/skills/rd-research-io/SKILL.md) | Codex 原生 Skill，专属使用说明。 |
| [.agents/skills/rd-research-io/scripts/research_io.py](.agents/skills/rd-research-io/scripts/research_io.py) | Research IO 唯一维护源码，两端均可复用；各自的使用方式见各自 DELIVERY，具体工具行为以源码为准。物理位置不改变共享归属。 |
| [shared/RESEARCH_MAP.md](shared/RESEARCH_MAP.md) | 共同研究导航；定位长期认知、专项研究和可复用方法。 |
| [shared/RESEARCH_MEMORY.md](shared/RESEARCH_MEMORY.md) | 跨方向长期经济认知。 |
| [shared/research/](shared/research/) | 专项长期知识、候选方法、必要正式成果引用及有价值的经济需求；由研究者按共同治理维护。 |
| [scripts/pack_research.sh](scripts/pack_research.sh) | 负责人生成角色资料包的实际实现。 |
| [scripts/sync_quant.sh](scripts/sync_quant.sh) | 负责人同步 Quant 只读源码参考；不部署 Quant。 |

Quant 是正式数据、配置、Run、Evaluation、Lineage 与业务契约的权威；临时证据、日志、派生统计和续接材料按各角色治理保存在仓库外。

## 3. 资料消费路径

- ChatGPT RD：`--chatgpt` 包包含 `RESEARCH_WORK.md`、`chatgpt-rd/`、`shared/` 及共享 `research_io.py`，不包含本地图、Codex 入口、专属治理及 `SKILL.md`；Quant 包单独提供。
- Codex RD：从现有 Git 工作区消费 `AGENTS.md`、共同治理、自身 DELIVERY、相关共享资产和 Skill；Quant 只读参考由负责人同步。实际工作区和运行路径见自身 DELIVERY，不以此地图推定机器状态。
- 辅助维护：`--assist` 包提供完整仓库资料（排除 `.git`），用于全局治理分析；不等同于实时 Git 状态、Project 设置或实际运行环境。

## 4. 维护边界

本地图随已授权的关键职责、入口、工具归属或打包消费关系变化更新，由负责人及获授权的治理维护者维护。研究者正常维护共同研究资产，不顺手修改本地图或角色治理。具体规则只在主责文件维护；研究专题的新增与组织见 `shared/RESEARCH_MAP.md`，不在此重复登记。无需为地图新增自动生成、同步或检查机制。
