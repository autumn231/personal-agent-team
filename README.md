<div align="center">

# personal-agent-team

**定位：本手册定义一套四角色协作规范——真人、经理 agent、执行者 agent、平台服务——使小团队规模的软件交付在免费层基础设施上受控运行。**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=flat-square)](LICENSE)
[![Docs: English](https://img.shields.io/badge/Docs-English-green?style=flat-square)](docs/00-glossary.md)
[![README: 中文](https://img.shields.io/badge/README-%E4%B8%AD%E6%96%87-orange?style=flat-square)](README.md)

</div>

[English version](README.en.md)

## 本架构的特点

- **轻量化**：本架构的日常运转不依赖本地电脑——开发者本人设计并持续迭代这套流程，日常以手机下达任务、做关键决策并执行最终验收，经理运行于订阅自带的云端沙箱，执行与构建位于免费层的工作节点。若使用者有自有电脑，亦可将其接入担任构建机角色，作为额外的工作节点。
- **低成本**：核心成本为一份主流 AI 订阅（执行者由 Google AI Pro 驱动）；构建、算力、真机测试、代码托管与备份均走各平台免费层。唯一例外：按量算力（如 Modal）即便只使用免费额度也需要绑银行卡；介意绑卡时，该环节可由免费层算力替代。
- **能力可拔插**：协作者按能力接口接入，替换供应商不改动工作流本体——远程算力可在 Kaggle 与 Colab 之间替换，托管与真机测试平台同理。新增或拔除一项能力只需调整接入配置与凭证存放，规范条款不变。
- **专业但不冗杂**：任务包、额度熔断、分级验证、发版门禁等完整纪律均已定义，但每条均按小规模设计——面向独立开发者与 2–5 人小团队，不需要重型多 agent 框架，也不需要专职运维。

---

## 这套体系是什么

面向独立开发者与 2–5 人小团队。正文文档为英文（主要读者为 agent），本页为中文导览。第一次接触请先看[快速上手](docs/90-quickstart.md)：两小时跑通第一个完整周期。

| 角色 | 担任者 | 职责 |
|---|---|---|
| 开发者（流程设计者） | 真人 | 设计并迭代本流程的角色边界、任务包契约与验收门禁；定方向与架构边界；在关键节点逐条决策；在真实设备上执行最终验收 |
| 经理 | Muse | 拆任务包、审代码、跑测试、出渲染预览、跨机摆渡、抽帧/看图验收、调度额度与节奏 |
| 执行者 | Antigravity（agy） | 按任务包写代码与制作脚本、跑构建与本机自检、以证据回报结果、发现问题时提出异议 |
| 协作者 | 平台与服务 | 按需接入的外部能力，清单见「目前可用的能力」一节 |

协作时序固定：**开发者定界与决策 → 经理拆包 → 执行者落地 → 经理验收 → 开发者终验**。分工边界即质量门禁。完整定义见 [团队架构](docs/01-team-architecture.md)（英文）。

```mermaid
flowchart TB
    B["开发者（流程设计者 · 真人）"]
    subgraph OFFICE["办公室（经理环境 · 枢纽）"]
        M["经理 · Muse"]
    end
    subgraph WORK["工作节点（Worker Node · 一台或多台，能力可合可分）"]
        E["执行者 · Antigravity（构建 · 签名）"]
        V["视频渲染 · 静帧 · 合成"]
        R["Blender 无头渲染"]
    end
    C["协作者（平台与服务）"]
    B -->|"1 定界与决策"| M
    M -->|"2 任务包"| E
    E -->|"3 以证据回报"| M
    M -->|"4 验收后的交付"| B
    M <-->|"任务与产物摆渡"| V
    M <-->|"模型、脚本与成片摆渡"| R
    C -.->|"按需提供能力"| M
    C -.->|"构建与测试能力"| E
```

体系运行在星型拓扑上：办公室是唯一枢纽，外接一台或多台工作节点（Worker Node），节点之间互不直连，跨机文件一律经办公室中转。工作节点按能力分工（执行者会话、构建、签名、视频渲染、3D 渲染等），一台机器可以兼任多项能力，也可以拆到多台——部署形态自由组合，规范只约束能力与边界。软件开发的最小闭环只需办公室＋一台带构建能力的工作节点。

- **办公室（经理环境）**：订阅自带的临时沙箱，承载协调、拆包、审查、调度与跨机摆渡，保存媒体素材正本，不跑构建。
- **工作节点（Worker Node）**：承载重活的机器，一台起步。构建机角色（构建、签名、执行者会话、3D 建模前道与长任务）是其中的核心能力组合；不存素材正本，构建缓存独占持久卷。见 [环境拓扑](docs/01-team-architecture.md#a9-environment-topology)（英文）。
- **渲染能力（视频 / 3D）**：可挂在独立的零凭证节点上，也可在同一台工作节点上以隔离边界运行；渲染对签名凭证零访问，素材只按单临时同步、用完即清。

成本结构：经理与执行者均为订阅制 AI 工具，其余能力优先使用各平台免费额度，流水线除一份主流 AI 订阅外无额外支出。这套流程由开发者本人设计：他定义分工与门禁、把控架构与验收口径，并保留脱离 AI 独立开发的基本能力；AI 承担的是可验证的执行与复核环节。

---

## 目前可用的能力

权威清单见 [协作者](docs/01-team-architecture.md#a5-collaborators) 与 [平台接入总表](docs/05-platform-access-and-credentials.md#p1-access-inventory)（均为英文）；免费额度与到期日只在 [依赖清单](docs/08-dependencies.md) 一处维护。本节只汇总状态，不复述额度数字。

### 在用

- **AI 订阅工具**：经理（Muse）与执行者（Antigravity）本体，订阅账号登录。
- **代码托管与 CI**：GitHub，版本管理、协作与持续集成。
- **远程算力**：Kaggle（GPU/TPU 免费额度，承载训练与批量任务）；Colab 为备用接入点，可用、当前闲置；Modal 为按量算力，按需启用。
- **云真机测试**：Firebase Test Lab，发版前在真实设备上执行冒烟轮次。
- **托管与备份**：EdgeOne Pages 发布 Web 项目；Google Drive 定时镜像同步工作区。
- **渲染能力**：视频渲染、静帧与合成、Blender 无头渲染，按需接入（独立节点或同机隔离边界）。
- **平台与检索**：Cloudflare（官方文档检索与 API 管理）；Parallel（经官方托管 MCP 做网页检索，匿名档、无凭证）；URNetwork（分布式网络代理出站）。
- **内容生产**：NotebookLM，基于来源的笔记本；API 能力面不完整，API 之外的功能走网页端或不用。
- **通知通道**：即时消息推送服务，向开发者送达交付与决策确认通知（服务商不具名）。

工作流层面的已验证能力：真实应用的持续迭代与发版、多项目并行维护、远程算力任务编排、内容与多媒体生产协作（文本、代码驱动视频、3D 建模渲染）、自动化值守。逐项定义见 [已验证能力](docs/04-capabilities-and-extensions.md#proven-capabilities)（英文）。

### 预留未启用

- **更多技术栈 Profile、多执行者、角色裂变、更大自动化**：均为预留扩展位，未经实测。见 [预留扩展路径](docs/04-capabilities-and-extensions.md#reserved-extension-paths)（英文）。

---

## 核心机制

- **决策先行（D0）**：方案类事项先完成全部调研，再逐条提交开发者决策确认。
- **任务包契约（D3）**：目标与验收口径、定义点、引用点、受影响测试、禁区与提交要求齐备；执行者在实现路径上自主，红线只约束结果。
- **额度熔断（D4）**：开工前、切会话、整单收尾三个必查点读取官方用量；触及阈值即按规定限制或停工，并写状态摘要。
- **模型分档（D1）**：默认中档；执行者啃不动时可自升一档并在汇报里注明；更高档位仅开发者显式指定时使用。
- **分级验证与多模型互审（D6）**：开发中与常规整单收尾只跑受影响测试及必要冒烟，全量测试仅在发版前（及含发版的整单收尾）运行；验收以书面验证记录为准，不认执行者自报；高风险交付支持不同模型交叉盲审（D6.15），执行者不自审，评审意见按目标档位校准、须带证据且仅作参考而非命令。
- **技能套装与停放区治理（D7.8）**：执行者技能按工作领域分套装常驻停放区，派活前扫描停放区并按活按需激活（支持多套装叠加），装前先报，且经理与执行者技能库存严格隔离、不混装。
- **先渲染后编包（D8）**：界面改动先以真实代码渲染预览、按改动大小分级确认后才打包；手绘示意图不得充当预览。
- **交付（D15）**：大版附验收清单，在真实设备上逐条执行；合线与发版解耦——经理验收通过即合线，真机验收门禁正式发版。

完整规范见 [开发工作流规范](docs/02-workflow-spec.md)（英文），Android 实现层见 [Android 技术栈包](docs/03-android-profile.md)（英文）。

---

## 仓库导览

| 目录 | 内容 |
|---|---|
| `docs/` | 规范正文（均为英文）：[术语表](docs/00-glossary.md)、[团队架构](docs/01-team-architecture.md)、[工作流规范](docs/02-workflow-spec.md)、[Android 技术栈包](docs/03-android-profile.md)、[能力与拓展](docs/04-capabilities-and-extensions.md)、[平台接入与凭证](docs/05-platform-access-and-credentials.md)、[实测经验与教训](docs/06-field-lessons.md)、[双流程攻坚手册（按需）](docs/07-dual-track-workflow.md)、[依赖清单](docs/08-dependencies.md)（额度与到期日单一来源）、[工作节点接入指南](docs/09-worker-node-setup.md)、[快速上手](docs/90-quickstart.md)；根目录另有 [Agent 接手入口](AGENT_BOOTSTRAP.md) 与 [更新日志](CHANGELOG.md) |
| `templates/` | [任务包](templates/task-package.md)、[回执](templates/result-envelope.md)、[交接摘要](templates/session-handoff.md)、[验证记录](templates/verification-record.md)、[常开规则范本](templates/always-on-rules.md)、[发版交付与验收清单](templates/release-checklist.md)（均为英文） |
| `checklists/` | [规则瘦身复核](checklists/rules-pruning.md)（英文） |
| `scripts/` | [引用完整性校验](scripts/check-references.py)、[派单与回执校验](scripts/validate-dispatch.py)、[交付门禁校验](scripts/validate-delivery.py)、[重型任务互斥锁](scripts/heavy-lock.sh)、[Gradle 双缓存](scripts/gradle-dual-cache.md)、[云真机冒烟](scripts/testlab-smoke.sh)、[用量快照钩子](scripts/usage-snapshot-hook.sh) |

---

## 如何套用这套手册

1. **备齐两个环境**：订阅自带的沙箱作办公室，另备一台小型云开发机作工作节点（免费层即可）；构建、签名与长任务只在工作节点执行。视频与 3D 渲染能力按需后挂（独立节点或同机隔离），起步不需要。见 [环境拓扑](docs/01-team-architecture.md#a9-environment-topology) 与 [工作节点接入指南](docs/09-worker-node-setup.md)（英文）。
2. **定四角色与时序**：开发者负责流程设计、定界决策与终验，经理负责拆包与验收，执行者只按任务包落地，协作者按需接入。见 [团队架构](docs/01-team-architecture.md)（英文）。
3. **先落三条纪律**：任务包契约（D3）、额度熔断（D4）与交付纪律（D15）先行，其余随后补齐。见 [开发工作流规范](docs/02-workflow-spec.md)（英文）。
4. **按需接协作者**：先接代码托管与通知通道；算力、云真机测试与备份按项目需要逐个接入，凭证按存放域分置。见 [平台接入与凭证](docs/05-platform-access-and-credentials.md)（英文）。
5. **先跑通一个小项目**：以一个完整版本周期（定界与决策 → 拆包 → 落地 → 验收 → 终验）验证分工与门禁，再扩到多项目并行。见 [已验证能力](docs/04-capabilities-and-extensions.md#proven-capabilities)（英文）。
6. **发版走门禁**：界面改动先渲染预览；云真机冒烟按 [D12](docs/02-workflow-spec.md#d12-cloud-device-testing) 的强制情形执行；大版在真机上执行验收清单。见 [发版清单](templates/release-checklist.md)（英文，含经理打包门禁一节）。

---

## 适用范围与诚实声明

本团队只实测过 Muse（经理）与 Antigravity（执行者）这一组合，其他 agent 未测试，不保证照搬即合用。与工具无关的部分——四角色分工、任务包契约、额度熔断、分级验证、先渲染后编包、真机验收——在设计上可平移到其他 agent 与技术栈；更换执行者主要替换工具配置，不改变方法本身。

手册中的免费额度数字为量级参考（截至写作时）；各平台政策会变化，以官方页面为准。

---

## 鸣谢

感谢提供兼容标准协议的按量付费 API 接口与各类免费层平台服务，使本工作流能够在低成本前提下按需扩展能力。

---

## 许可证

MIT，见 [LICENSE](LICENSE)。
