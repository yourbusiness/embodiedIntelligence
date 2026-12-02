# 算力平台选型：为什么外挂 x86（x86 vs Orin 全记录）

> **用途**：记录"外挂 x86 算力机"从约束到定案的完整推导，供 `plan/index.md` §3/§5/§10-19、`purchase/index.md` §2.3 引用。
> **价格口径**：2026-11-24～26 渠道检索量级，**下单前以书面询价为准**。
> **日期**：2026-12-01（现场机改为 A2 标准版，证据表与 §5 的 P3 口径同步；原 2026-11-27）。

---

## 1. 结论

1. **机载算力不用 Go2 板载 Orin，另配外挂 x86 迷你主机**（随机器人移动的"算力背包"）：Jazzy 官方二进制只支持 Ubuntu 24.04，板载 Orin 出厂 20.04 且宇树不支持刷机（2026-11-24/26 定案）。
2. **外挂形态选 x86，不选外挂 Jetson Orin**：JetPack 7.2（2026-06 起）已让 Orin 支持 Ubuntu 24.04，技术上能跑 Jazzy；但不选的理由转为**成本（完整节点约 5,500–8,000 元 vs x86 4,500–5,500 元）、需自选载板/散热/供电、ARM 与 JetPack 的维护成本**，而本阶段推理不是瓶颈。
3. **识别推理首版也在外挂 x86（CPU/ONNX）**，板载 Orin 的 TensorRT 作为速度不够时的后续提速方案（2026-11-26 定案）。
4. 采购口径：迷你主机约 3,300 元 + 供电/支架/备份盘配套，全套约 4,500–5,500 元；T+0 与验证机同期下单。

## 2. 背景

Go2 EDU Plus 的算力在拓展坞里（Orin NX），但那是 ARM + JetPack 的封闭组合。项目软件栈选的是 ROS 2 Jazzy + Nav2 + Gazebo Harmonic，Jazzy 官方二进制只吃 Ubuntu 24.04。两者的交集是空的，必须先决定"算力放在哪、跑什么系统"。

## 3. 约束链条（推导过程）

### 3.1 第一层：不刷机

- Go2 板载 Orin 出厂 **Ubuntu 20.04 / JetPack 5.1.1**，官方不支持刷机；拓展坞 SDK 与系统改动会导致二维码回充程序失效（`plan/index.md` §10-19）。
- 因此板载环境固定为 20.04，**跑不了需要 24.04 的 ROS 2 Jazzy**。

### 3.2 第二层：不刷机的前提下有哪些路

| 备选 | 结论 | 原因 |
|---|---|---|
| 刷社区 JetPack 7 | 不选 | 宇树不支持；改动拓展坞会影响回充；失败即变砖，风险不可控 |
| 用板载原生栈（Ubuntu 20.04 + ROS 2 Foxy） | 不选 | Foxy 已停止维护多年，不能再作为产品基线 |
| 用 Humble（需 22.04） | 不选 | 上 Orin 同样要刷机；且 Humble 2027-05 停服，正好卡在试点期 |
| 只用厂商 DDS SDK 自己做导航 | 不选 | 等于自研导航，违背"不自研 SLAM/导航"原则 |
| **外挂一台 x86 跑 Jazzy** | **选定** | 不动机器人本体的任何软件，导航全栈有完整运行环境 |

### 3.3 第三层：外挂什么

外挂算力有两种主流形态：x86 迷你主机，和 Jetson Orin 模块 + 载板。

| 维度 | 外挂 x86（选定） | 外挂 Orin |
|---|---|---|
| 架构 | x86-64（如 R7-8845HS，8 核 16 线程） | ARM64 + NVIDIA GPU（Ampere） |
| 系统 | **Ubuntu 24.04 + ROS 2 Jazzy 原生** | JetPack 5.x→20.04、6.x→22.04；**JetPack 7.2（2026-06 起）支持 Orin，Ubuntu 24.04 + 内核 6.8，可原生跑 Jazzy** |
| 推理 | CPU/ONNX，能跑但慢 | **TensorRT 加速，明显更快** |
| 功耗 | 30–40W（BIOS 锁 35W 档） | 约 7–25W（Nano/NX），AGX 可到 60W |
| 形态 | 迷你主机约 0.7kg，双 2.5G 网口 + 1TB SSD | 模块 + 载板，更小更轻，网口/存储取决于载板 |
| 价格 | 约 3,300 元（32GB+1TB 整机） | Orin Nano Super 开发套件 $399、Orin NX 16GB 模块 $999（1KU+，2026-07 涨价后官方口径）；整机节点约 $766–1,100（含载板、存储、散热），约 5,500–8,000 元 |
| 生态 | 几乎没有兼容性坑 | ARM 兼容、驱动绑 JetPack、刷机与升级风险 |
| 供货 | 京东现货 | 渠道周期不定 |

**选定理由**（2026-11-26 复核后修正）：早前"Orin 跑不了 24.04"的判断在 JetPack 7.2 发布后已不成立，Orin 现在也能原生跑 Jazzy。真正拉开差距的是：

1. **成本**：x86 整机约 3,300 元、全套 4,500–5,500 元；Orin 完整节点 5,500–8,000 元，且需自选载板、散热、供电。
2. **维护面**：x86 是普通 Ubuntu，出问题按常规排查；Orin 绑 JetPack、驱动与 BSP，升级要整机重刷（官方明示不能 `apt upgrade` 跨大版本）。
3. **本阶段不需要 GPU**：识别推理首版在外挂 x86（CPU/ONNX），瓶颈未出现前，为 GPU 提前付溢价不划算。
4. **生态与调试**：普通 Ubuntu，同一套环境跑 Nav2、Gazebo、RViz，上背前兼作 CI 主机，团队零成本上手。

### 3.4 第四层：推理放哪

| 方案 | 结论 |
|---|---|
| 首版全在外挂 x86（CPU/ONNX） | **选定**（2026-11-26） |
| 一开始就迁板载 Orin（TensorRT 服务） | 不选：JP5.1.1 环境封闭、调试链路长，且与"首版先跑通"的目标冲突 |
| 外挂 Orin 专跑推理 + x86 管导航 | 暂不选：两台机、两套环境，成本与复杂度都上升 |

**何时才考虑 Orin**：JP7.2 之后技术上已无障碍，触发条件变为需求而不是系统——推理成为瓶颈（多路视频实时检测）、功耗/重量敏感（续航、载荷）、或现场要求车载级环境适应。届时再评估"x86 管导航 + Orin 管推理"的双机方案。

## 4. 证据表

| 事实 | 等级 | 来源 | 日期 | 原文摘录或转述 | 置信度 |
|---|---|---|---|---|---|
| Go2 板载 Orin 出厂 Ubuntu 20.04 / JetPack 5.1.1，宇树不支持刷机 | 【官方+项目文档】 | `plan/index.md` §2、§10-19 | 2026-11-24/26 | "出厂 JP5.1.1/Ubuntu 20.04 不跑 Jazzy" | 高 |
| ROS 2 Jazzy 官方二进制仅支持 Ubuntu 24.04 | 【官方】 | ROS 2 文档（`plan/index.md` §3 引用） | 2026-11-24 | Jazzy 目标平台 Ubuntu 24.04 | 高 |
| Foxy 已停服；Humble 2027-05 停服 | 【官方】 | endoflife.date / REP-2000（`plan/index.md` §3 引用） | 2026-11-24 | "Foxy 已停服三年不可用" | 高 |
| 拓展坞对外供电 12V/3A + 5V/3A（约 51W），不足以带动算力机 | 【项目文档】 | `plan/index.md` §5（拓展坞输出 12V/3A、5V/3A） | 2026-11-26 | "不能只靠狗供电" | 中 |
| 拓展坞 XT30 口另有一路 16–45V（峰值 60V）对外供电，官方说明用于给机械臂供电；电流能力未写 | 【官方】 | 宇树《附加设备》电气接口表 https://support.unitree.com/home/zh/developer/Payload （2026-11-26 curl 直取 CDN 正文） | 2026-11-26 | 两路 16–45V 输入：一路给拓展坞供电，一路对外给机械臂供电（原文转述） | 高（电流能力待厂商确认） |
| 外挂 x86 规格：≥8 核 / 32GB / 1TB / 双千兆 / Wi-Fi 6 / ≤1.5kg / 上电自启 | 【项目文档】 | `purchase/index.md` §2.3 | 2026-11-26 | 采购规格要求 | 高 |
| 迷你主机约 3,300 元，全套 4,500–5,500 元 | 【渠道】 | `purchase/index.md` §2.3 | 2026-11-26 | "4,500–5,500 元（2026-11 检索，按实时价）" | 中（待询价） |
| 现场机 A2 标准版板载 x86 i7 用户开发单元，出厂 Ubuntu 22.04，官方写明可部署用户程序 | 【官方】 | 宇树 A2 开发指南《用户开发单元说明》《快速开发》，地址见 `research/hardware/production.md` §8 #5–#6 | 2026-12-01 | "您可以将您的程序部署在此计算机中" | 高 |
| **JetPack 7 完整支持 Orin 与 Thor，基于 Ubuntu 24.04 LTS + 内核 6.8** | 【官方】 | NVIDIA JetPack 页面 developer.nvidia.com/embedded/jetpack（本次 curl 直取，2026-11-26） | 2026-11-26 | "JetPack 7 gives you full support for the NVIDIA Jetson Orin™ and Thor™ platform… Built on Linux Kernel 6.8 and Ubuntu 24.04 LTS" | 高 |
| JetPack 7.2（2026-06/07 发布）首次把 Orin 全系带入 JP7 栈；不支持从 JP6 `apt upgrade`，需整机重刷 | 【官方+第三方】 | NVIDIA 页面（7.2 表述）+ Seeed/RidgeRun/AVerMedia 迁移说明 | 2026-06～11 | "Starting with JetPack 7.2…"；"Do not apt upgrade from JetPack 6 → 7" | 中—高 |
| Jetson 价格（2026-07 涨价后）：Orin Nano Super 开发套件 $399；Orin NX 16GB 模块 $999（1KU+）；NX 8GB $649 | 【第三方转载官方 FAQ】 | NotebookCheck 2026-07-22（2026-10-05 更新）；physicalailab 2026-10-25/11-14 复核 | 2026-10 | "quietly increases Jetson prices by up to 101%"，价格表与官方 FAQ 一致 | 中（官方 FAQ 原文未直取） |
| 完整 Orin NX 16GB 节点约 $766–1,100（模块+载板+存储+散热+电源） | 【第三方】 | physicalailab / qscompute 2026 | 2026-08～10 | "module ≠ system… A complete NX 16GB production node lands around $766–$1,100" | 中 |

## 5. 对项目的影响

- **技术栈**：Nav2、SLAM、巡检编排、识别推理全部跑在外挂 x86 的 Jazzy 环境；板载 Orin 只做厂商自带的二维码回充服务（`plan/index.md` §10-19）。
- **采购**：批次一必备项，T+0 与验证机同期下单（`purchase/index.md` §2.3）。
- **团队**：省掉"ARM 交叉编译、JetPack 驱动、刷机"三类问题，直接按普通 Ubuntu 开发；支架与走线由研发 A（机载集成）负责设计，加工可外包（3D 打印/钣金），装好后实测振动。
- **P3**：现场机 A2 标准版用板载 x86 i7 运行全部软件（出厂 Ubuntu 22.04，Jazzy 走容器或重装，待确认），外挂机不上现场机、退役转测试机，无重复投资（见 `research/hardware/production.md` §6）。
- **风险**：CPU 推理慢于 TensorRT；识别帧率不达标时需迁移 Orin，属已识别风险。

## 6. 冲突与未确认

**已确认**

- 板载 Orin 不跑 Jazzy、不刷机（官方 + 项目文档双重口径）。
- 外挂 x86 与验证机同期采购。

**冲突**

- **已解决的冲突**：本文 2026-11-26 初稿写"Orin 跑不了 Ubuntu 24.04"，当日复核 NVIDIA 官方页面后作废——JetPack 7 起 Orin 已支持 24.04 + 内核 6.8。结论仍为外挂 x86，但理由改为成本、维护面与当前不需要 GPU（见 §3.3 选定理由）。
- 早期版本曾讨论"Orin 只做推理 / 首版内存留 x86"，2026-11-26 统一为"首版推理在外挂 x86，Orin 作后续提速"。

**未确认**

1. NVIDIA 官方 FAQ 的涨价原文未直取（价格经两家第三方交叉核对，口径一致）——以官网/经销商询价为准。
2. 若识别项数量增加导致 CPU 推理不足，迁移 Orin 的具体方案、载板选型与工期——待实测。
3. Orin 节点的实测功耗、散热与供货周期——待询价与试用。
4. 外挂 x86 的振动、散热——装机后实测（Go2 仅用于办公区，不做防护等级要求）；XT30 口对外供电的电流能力——待厂商确认。

## 7. 建议

| 建议 | 状态 | 日期 |
|---|---|---|
| 外挂 x86 迷你主机，规格按 `purchase/index.md` §2.3 | **已采纳** | 2026-11-26 |
| 推理首版放外挂 x86，Orin 作后续提速 | **已采纳** | 2026-11-26 |
| 装机后做振动/散热/续航实测 | 待执行 | — |
| 识别帧率不足时再评估 Orin 迁移或双机方案 | 待触发 | — |

## 8. 来源

**官方**

- ROS 2 文档（Jazzy 目标平台 Ubuntu 24.04）、REP-2000 / endoflife.date（Foxy、Humble 生命周期）。
- 宇树官方手册与 SDK（板载环境、拓展坞供电、不支持刷机）——经 `plan/index.md` §2/§10-19 引用。
- NVIDIA JetPack 页面（2026-11-26 curl 直取）："JetPack 7 gives you full support for the NVIDIA Jetson Orin™ and Thor™ platform… Built on Linux Kernel 6.8 and Ubuntu 24.04 LTS"。https://developer.nvidia.com/embedded/jetpack
- NotebookCheck（2026-07-22，2026-10-05 更新）：Jetson 涨价（Orin Nano Super $249→$399、Orin NX 16GB $599→$999）。https://www.notebookcheck.net/Nvidia-quietly-increases-Jetson-prices-by-up-to-101.1348323.0.html
- physicalailab（2026-10-25/11-14 复核）：Jetson 产品线价格与整机节点成本。https://physicalailab.io/en/nvidia-jetson-lineup-price-memory-tops-2026/

**渠道**

- `purchase/index.md` §2.3（极摩客 K8 Plus / 铭凡 UM880 Pro / 零刻 SER8，2026-11 检索）。

**项目内部**

- `plan/index.md` §3（算力约束）、§5（外挂算力预算行）、§6.2（P1/P2 里程碑）、§10-19（机载算力方案）。
- `research/hardware/production.md` §6（现场机的算力与验收要点）。
