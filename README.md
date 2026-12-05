<div align="center">

# personal-agent-team

**定位：本手册定义一套四角色协作规范——真人、经理 agent、执行者 agent、平台服务——使小团队规模的软件交付在免费层基础设施上受控运行。**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=flat-square)](LICENSE)
[![Docs: English](https://img.shields.io/badge/Docs-English-green?style=flat-square)](docs/00-glossary.md)
[![README: 中文](https://img.shields.io/badge/README-%E4%B8%AD%E6%96%87-orange?style=flat-square)](README.md)

</div>

[English version](README.en.md)

## 本架构的特点

- **轻量化**：本架构的日常运转不依赖本地电脑——老板以手机下达决策并执行最终验收，经理运行于订阅自带的云端沙箱，执行与构建位于免费层的云端工作机。若使用者有自有电脑，亦可将其接入担任构建机角色，作为额外的工作节点。
- **低成本**：核心成本为一份主流 AI 订阅（执行者由 Google AI Pro 驱动）；构建、算力、真机测试、代码托管与备份均走各平台免费层。唯一例外：按量算力（如 Modal）即便只使用免费额度也需要绑银行卡；介意绑卡时，该环节可由免费层算力替代。
- **能力可拔插**：协作者按能力接口接入，替换供应商不改动工作流本体——远程算力可在 Kaggle 与 Colab 之间替换，托管与真机测试平台同理。新增或拔除一项能力只需调整接入配置与凭证存放，规范条款不变。
- **专业但不冗杂**：任务包、额度熔断、分级验证、发版门禁等完整纪律均已定义，但每条均按小规模设计——面向独立开发者与 2–5 人小团队，不需要重型多 agent 框架，也不需要专职运维。

## 目录

- [本架构的特点](#本架构的特点)
- [这套体系是什么](#这套体系是什么)
- [目前可用的能力](#目前可用的能力)
- [核心机制](#核心机制)
- [仓库导览](#仓库导览)
- [如何套用这套手册](#如何套用这套手册)
- [适用范围与诚实声明](#适用范围与诚实声明)
- [鸣谢](#鸣谢)
- [许可证](#许可证)

---

## 这套体系是什么

本手册面向独立开发者与 2–5 人小团队。正文文档为英文（主要读者为 agent），本页为中文导览。第一次接触请先看[快速上手](docs/90-quickstart.md)：两小时跑通第一个完整周期。

| 角色 | 担任者 | 职责 |
|---|---|---|
| 老板 | 真人 | 定方向；在关键节点逐条拍板；在真实设备上执行最终验收 |
| 经理 | Muse | 拆任务包、审代码、跑测试、出渲染预览、跨机摆渡、抽帧/看图验收、调度额度与节奏 |
| 执行者 | Antigravity（agy） | 按任务包写代码与制作脚本、跑构建与本机自检、以证据回报结果、发现问题时提出异议 |
| 协作者 | 平台与服务 | 按需接入的外部能力，清单见「目前可用的能力」一节 |

协作时序固定：**老板拍板 → 经理拆包 → 执行者落地 → 经理验收 → 老板终验**。经理不代执行者写代码，执行者不越过经理交付，老板不介入实现细节。分工边界即质量门禁。完整定义见 [团队架构](docs/01-team-architecture.md)（英文）。

```mermaid
flowchart TB
    B["老板（真人）"]
    subgraph OFFICE["办公室（经理环境 · 枢纽）"]
        M["经理 · Muse"]
    end
    subgraph WORK["工作机（构建机）"]
        E["执行者 · Antigravity"]
    end
    subgraph EDIT["剪辑区（视频节点）"]
        V["视频渲染 · 静帧 · 合成"]
    end
    subgraph RENDER["渲染区（3D 节点）"]
        R["Blender 无头渲染"]
    end
    C["协作者（平台与服务）"]
    B -->|"1 定方向、逐条拍板"| M
    M -->|"2 任务包"| E
    E -->|"3 以证据回报"| M
    M -->|"4 验收后的交付"| B
    M <-->|"任务与产物摆渡"| V
    M <-->|"模型、脚本与成片摆渡"| R
    C -.->|"按需提供能力"| M
    C -.->|"构建与测试能力"| E
```

体系运行在四个环境上，呈星型拓扑：办公室是唯一枢纽，三台工作节点互不直连，跨机文件一律经办公室中转。

- **办公室（经理环境）**：订阅自带的临时沙箱，只承载协调、拆包、审查、调度与跨机摆渡，并保存媒体素材正本，不跑构建。
- **工作机（构建机）**：免费层的云端开发机，承载构建、签名、执行者会话、3D 建模前道与长任务；现行参考配置为 InstaBox 免费档一台，4 vCPU、8 GB 内存（截至写作时）。不装视频渲染工具链、不存媒体素材正本，磁盘留给构建。见 [环境拓扑](docs/01-team-architecture.md#a9-environment-topology)（英文）。
- **剪辑区（视频节点）**：免费层沙箱服务器，承载代码驱动视频的渲染、关键帧静帧与合成；不存任何凭证。
- **渲染区（3D 节点）**：免费层容器，承载 Blender 无头渲染（光影、材质、相机）；不存任何凭证。

软件开发的最小闭环仍是办公室＋工作机两个环境；剪辑区与渲染区是按需挂载的免费层专用节点，只在做视频或 3D 流水线时接入，不增加成本。

成本结构：经理与执行者均为订阅制 AI 工具；构建、算力、真机测试、代码托管与备份优先使用各平台免费额度。流水线本身除一份主流 AI 订阅外无额外支出。真人职责仅两项：拍板与终验。

---

## 目前可用的能力

平台能力的权威清单见 [协作者](docs/01-team-architecture.md#a5-collaborators) 与 [平台接入总表](docs/05-platform-access-and-credentials.md#p1-access-inventory)（均为英文），免费额度与到期日只在 [依赖清单](docs/08-dependencies.md) 一处维护；本节只汇总状态，不复述额度数字。

### 在用

- **AI 订阅工具**：经理（Muse）与执行者（Antigravity）本体，订阅账号登录。
- **代码托管与 CI**：GitHub，版本管理、协作与持续集成。
- **远程算力**：Kaggle，GPU/TPU 免费额度承载训练与批量任务。
- **远程算力（备用）**：Colab，GPU 笔记本会话的备用接入点；可用，当前闲置。
- **按量算力**：Modal，按量计费的算力，按需启用。
- **云真机测试**：Firebase Test Lab，发版前在真实设备上执行冒烟轮次。
- **边缘托管**：EdgeOne Pages，发布 Web 项目。
- **云存储备份**：Google Drive，工作区定时镜像同步。
- **视频渲染节点**：剪辑区，免费层沙箱服务器，承载代码驱动视频的渲染、关键帧静帧与合成，按需接入。
- **3D 渲染节点**：渲染区，免费层容器，承载 Blender 无头渲染，按需接入。
- **通知通道**：即时消息推送服务，向老板送达交付与拍板通知（服务商不具名）。
- **平台服务与文档**：Cloudflare，官方文档检索与经 API 管理平台资源。
- **内容生产**：NotebookLM，基于来源的笔记本；其 API 能力面不完整，API 之外的功能走网页端或不用。
- **网页检索**：Parallel，经官方托管 MCP 做搜索、抓取与类型化决策；匿名档接入，无凭证。
- **网络出口**：URNetwork，经分布式网络代理出站。

工作流层面的已验证能力：真实应用的持续迭代与发版、多项目并行维护、远程算力任务编排、内容与多媒体生产协作（文本、代码驱动视频、3D 建模渲染）、自动化值守。逐项定义见 [已验证能力](docs/04-capabilities-and-extensions.md#proven-capabilities)（英文）。

### 预留未启用

- **更多技术栈 Profile、多执行者、角色裂变、更大自动化**：均为预留扩展位，未经实测。见 [预留扩展路径](docs/04-capabilities-and-extensions.md#reserved-extension-paths)（英文）。

---

## 核心机制

- **决策先行（D0）**：方案类事项先完成全部调研，再逐条提交老板确认。
- **任务包契约（D3）**：每份任务包含目标与验收口径、定义点、引用点、受影响测试、禁区与提交要求；执行者在实现路径上自主，红线只约束结果。
- **额度熔断（D4）**：在开工前、切会话与整单收尾三个必查点读取官方用量；触及阈值即按规定限制或停工，并写状态摘要。
- **模型分档（D1）**：默认中档（Tier-Mid）；执行者啃不动时可自升一档，并在汇报里提一句；更高档位仅老板点名时使用。
- **分级验证（D6）**：开发中只跑受影响测试；全量仅在整单收尾与发版前各跑一次；验收以书面验证记录为准，不认执行者自报。
- **先渲染后编包（D8）**：界面改动先以真实代码渲染预览，按改动大小分级确认后才打包；手绘示意图不得充当预览。
- **交付（D15）**：大版附验收清单，在真实设备上逐条执行；合线与发版解耦——经理验收通过即合入主线，真机验收门禁正式发版。

完整规范见 [开发工作流规范](docs/02-workflow-spec.md)（英文），Android 实现层见 [Android 技术栈包](docs/03-android-profile.md)（英文）。

---

## 仓库导览

| 目录 | 内容 |
|---|---|
| `docs/` | [术语表](docs/00-glossary.md)、[团队架构](docs/01-team-architecture.md)、[工作流规范](docs/02-workflow-spec.md)、[Android 技术栈包](docs/03-android-profile.md)、[能力与拓展](docs/04-capabilities-and-extensions.md)、[平台接入与凭证](docs/05-platform-access-and-credentials.md)、[实测经验与教训](docs/06-field-lessons.md)、[双流程（席位与成本模式）](docs/07-dual-track-workflow.md)、[依赖清单（额度与到期日单一来源）](docs/08-dependencies.md)、[快速上手（两小时跑通第一个周期）](docs/90-quickstart.md)（均为英文）；根目录另有 [更新日志](CHANGELOG.md) 与 [交叉引用索引](index.md)（按条款号查定义与引用关系） |
| `templates/` | [任务包](templates/task-package.md)、[交接摘要](templates/session-handoff.md)、[验证记录](templates/verification-record.md)、[常开规则范本](templates/always-on-rules.md)、[发版交付与验收清单](templates/release-checklist.md)（均为英文） |
| `checklists/` | [额度熔断清单](checklists/quota-circuit-breaker.md)、[发版门禁](checklists/release-gate.md)、[规则瘦身复核](checklists/rules-pruning.md)（均为英文） |
| `scripts/` | [重型任务互斥锁](scripts/heavy-lock.sh)、[Gradle 双缓存](scripts/gradle-dual-cache.md)、[云真机冒烟](scripts/testlab-smoke.sh)、[用量快照钩子](scripts/usage-snapshot-hook.sh) |

---

## 如何套用这套手册

1. **备齐两个环境**：以订阅自带的沙箱作办公室，另备一台小型云开发机作工作机（免费层即可）；构建、签名与长任务只在工作机执行。视频与 3D 专用节点按需在后续挂接，起步不需要。见 [环境拓扑](docs/01-team-architecture.md#a9-environment-topology)（英文）。
2. **定四角色与时序**：老板只拍板与终验，经理只拆包与验收，执行者只按任务包落地，协作者按需接入。见 [团队架构](docs/01-team-architecture.md)（英文）。
3. **先落三条纪律**：任务包契约（D3）、额度熔断（D4）与交付纪律（D15）先行，其余机制随后补齐。见 [开发工作流规范](docs/02-workflow-spec.md)（英文）。
4. **按需接协作者**：先接代码托管与通知通道；算力、云真机测试与备份按项目需要逐个接入，凭证按存放域分置。见 [平台接入与凭证](docs/05-platform-access-and-credentials.md)（英文）。
5. **先跑通一个小项目**：以一个完整版本周期（拍板 → 拆包 → 落地 → 验收 → 终验）验证分工与门禁，再扩大到多项目并行。见 [已验证能力](docs/04-capabilities-and-extensions.md#proven-capabilities)（英文）。第一个周期的具体走法见[快速上手](docs/90-quickstart.md)。
6. **发版走门禁**：界面改动先渲染预览；云真机冒烟按 [D12](docs/02-workflow-spec.md#d12-cloud-device-testing) 的强制情形执行；大版在真机上执行验收清单。见 [发版门禁](checklists/release-gate.md)（英文）。

---

## 适用范围与诚实声明

本团队只实测过 Muse（经理）与 Antigravity（执行者）这一组合，其他 agent 未测试，不保证照搬即合用。与具体工具无关的部分——四角色分工、任务包契约、额度熔断、分级验证、先渲染后编包、真机验收——在设计上可平移到其他 agent 与技术栈；更换执行者主要替换工具配置，不改变方法本身。

手册中的免费额度数字为量级参考（截至写作时）；各平台政策会变化，以官方页面为准。

---

## 鸣谢

感谢好好用 API（hhyapi.cc）为本工作流的按量付费席位提供模型服务支持。

---

## 许可证

MIT，见 [LICENSE](LICENSE)。
