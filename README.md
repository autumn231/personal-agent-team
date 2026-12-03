# personal-agent-team

**定位：本手册定义一套四角色协作规范——真人、经理 agent、执行者 agent、平台服务——使一个小团队规模的软件交付在免费层基础设施上受控运行。**

[English version](README.en.md)

## 适用范围与成本结构

本手册面向独立开发者与 2–5 人小团队，正文为英文（主要读者为 agent），本页为中文导览。

- **成本**：经理与执行者均为订阅制 AI 工具；构建、算力、真机测试、代码托管与备份优先使用各平台免费额度。流水线本身除一份主流 AI 订阅外无额外支出。
- **门槛**：不自建服务器集群，不引入重型多 agent 框架。一台可远程登录的小型机器加若干平台账号即可启动。
- **额度**：按手册的分档（D1）与熔断（D5）纪律使用，免费层加一份订阅足以支撑小型开发者的日常迭代节奏。
- **真人职责**：仅两项——拍板与终验。拆任务、写代码、跑测试、整理交付均由 agent 完成。

## 角色

| 角色 | 担任者 | 职责 |
|---|---|---|
| 老板 | 真人 | 定方向；在关键节点逐条拍板；在真实设备上执行最终验收 |
| 经理 | Muse | 拆任务包、审代码、跑测试、出渲染预览验收、调度额度与节奏 |
| 执行者 | Antigravity（agy） | 按任务包写代码、跑构建、以证据回报结果、发现问题时提出异议 |
| 协作者 | 平台与服务 | 按需接入的外部能力：算力、真机验证、代码托管、通知、备份 |

协作时序固定：**老板拍板 → 经理拆包 → 执行者落地 → 经理验收 → 老板终验**。经理不代执行者写代码，执行者不越过经理交付，老板不介入实现细节。分工边界即质量门禁。完整定义见 [团队架构](docs/01-team-architecture.md)（英文）。

## 核心机制

- **决策先行（D0）**：方案类事项先完成全部调研，再逐条提交老板确认。
- **任务包契约（D3）**：每份任务包含目标与验收口径、定义点、引用点、受影响测试、禁区与提交要求；执行者在实现路径上自主，红线只约束结果。
- **额度熔断（D5）**：开工前与每批之间读取官方用量；触及阈值即按规定限制或停工，并写状态摘要。
- **模型分档（D1）**：按难度分 Tier-Low / Tier-Mid / Tier-High，取能通过验证的最低档，升档须有失败证据。
- **分级验证（D6）**：开发中只跑受影响测试；全量仅在整单收尾与发版前各跑一次。
- **先渲染后编包（D9）**：界面改动先以真实代码渲染预览，老板批准后才打包；手绘示意图不得充当预览。
- **真机验收（D10）**：每版附验收清单，在真实设备上逐条执行；验收通过后才合入主线。

完整规范见 [开发工作流规范](docs/02-workflow-spec.md)（英文），Android 实现层见 [Android 技术栈包](docs/03-android-profile.md)（英文）。

## 能力范围

已实战验证：真实应用的持续迭代与发版、多项目并行维护、远程算力任务编排、内容生产协作、自动化值守。已预留但未启用：更多技术栈 Profile、多个执行者、角色裂变、付费层扩容、更大自动化。逐项清单与边界见 [能力与拓展](docs/04-capabilities-and-extensions.md)（英文）。

## 仓库导览

| 目录 | 内容 |
|---|---|
| `docs/` | [术语表](docs/00-glossary.md)、[团队架构](docs/01-team-architecture.md)、[工作流规范](docs/02-workflow-spec.md)、[Android 技术栈包](docs/03-android-profile.md)、[能力与拓展](docs/04-capabilities-and-extensions.md)、[平台接入与凭证](docs/05-platform-access-and-credentials.md)、[实测经验与教训](docs/06-field-lessons.md)（均为英文） |
| `templates/` | [任务包](templates/task-package.md)、[交接摘要](templates/session-handoff.md)、[常开规则范本](templates/always-on-rules.md)、[发版交付与验收清单](templates/release-checklist.md)（均为英文） |
| `checklists/` | [额度熔断清单](checklists/quota-circuit-breaker.md)、[发版门禁](checklists/release-gate.md)、[规则瘦身复核](checklists/rules-pruning.md)（均为英文） |
| `scripts/` | [重型任务互斥锁](scripts/heavy-lock.sh)、[Gradle 双缓存](scripts/gradle-dual-cache.md)、[云真机冒烟](scripts/testlab-smoke.sh)、[用量快照钩子](scripts/usage-snapshot-hook.sh) |

## 适用边界

本团队只实测过 Muse（经理）与 Antigravity（执行者）这一组合，其他 agent 未测试，不保证照搬即合用。与具体工具无关的部分——四角色分工、任务包契约、额度熔断、分级验证、先渲染后编包、真机验收——在设计上可平移到其他 agent 与技术栈；更换执行者主要替换工具配置，不改变方法本身。

手册中的免费额度数字为量级参考（截至写作时）；各平台政策会变化，以官方页面为准。

## 许可证

MIT，见 [LICENSE](LICENSE)。
