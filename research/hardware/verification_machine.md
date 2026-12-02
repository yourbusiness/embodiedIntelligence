# 验证机选型：为什么是宇树 Go2 EDU Plus（不含外接雷达）

> **用途**：记录验证机选型从候选对比到定案的完整过程，含外接雷达的去留理由。供 `plan/index.md` §5/§10-5、`purchase/index.md` §2.2 引用。
> **价格口径**：2026-11-24～26 公开渠道量级（§12 为 2026-11-30 检索），**下单前以官方/渠道书面询价为准**。
> **日期**：2026-12-01（同日二次：按宇树 As2 官方开发指南与国内采购公告复核，修正 §3、§12.6–12.8、§14 中 As2 的过时表述，定案不变；此前：现场机改为 A2 标准版，§1、§12、§13、§14 中"换 B2"的口径同步，引用随文件夹调整同步；原 2026-11-30：补充 §12 再论证、§13 必要性边界、§14 As2 专项调研；更早为 2026-11-26）。

---

## 1. 结论

1. **验证机定为宇树 Go2 EDU Plus，NX 拓展坞（Orin NX 16GB/100 TOPS），不含外接雷达**（2026-11-26 定案）。
2. 预算按 5–6 万元预留：国内"智能版"即 100 TOPS（NX）拓展坞、不含外接雷达，渠道价 ¥44,999–49,999；含 Mid-360 的激光智能版 7–8 万元，本期不买。
3. 外接雷达不进本期：我们不采用宇树的 SLAM 导航服务，雷达的官方用途在本项目不成立；建图导航用机身雷达，回充用前置相机。
4. 充电桩随验证机同单采购（扫码回充要求 NX 拓展坞，与雷达无关）。
5. T+0 下单，交期按 4–6 周估；晚下单一天整体顺延一天。
6. **2026-11-30 复核：定案不变。** 对照 2026-11 机器人开发的主流做法与团队实际情况，Go2 EDU Plus 仍是唯一同时满足全部约束的机型；As2 EDU 的配置已由宇树官方文档明确，Lite3 官方规格无自主充电。详见 §12。

## 2. 背景

团队零机器人经验，必须在仿真之外拿到一台真机，验证真实话题/消息类型/QoS、传感器时间戳、DDS 拓扑、雷达型号与帧率、供电与载荷、SDK/固件版本——这些仿真替代不了。同时这台机器要贯穿开发、联调、测试、演示，直到 P3 进厂前。

选型约束三条：**必须完整二开**（SDK + ROS 2）、**必须能自动回充**（PID 闭环巡检的前提）、**预算可控**。

## 3. 候选对比（2026-11 同轮询价）

| | 宇树 Go2 EDU Plus（首选） | 云深处 绝影 Lite3 激光版 | 宇树 As2（2026 新品） |
|---|---|---|---|
| 价格 | 国内"智能版"即 100 TOPS（NX）拓展坞、不含外接雷达，渠道价 4.5–5 万；预算上浮按 5–6 万预留（激光智能版 7–8 万，本期不买） | 8.6–8.9 万 | EDU 国内约 8.5–9.7 万（2026-09～11 高校采购公告口径，待官方询价） |
| 二开与生态 | 官方 SDK + ROS2，**社区先例最多**（Nav2 官网收录） | 官方称支持 SDK/API；ROS2 细节与集成先例查不到公开佐证 | 同属宇树 SDK 生态；新机社区先例几乎为零 |
| 自动回充 | ✅ 官方二维码回充服务（NX 拓展坞运行，不需外接雷达） | ⚠️ 未查到公开的充电桩/回充资料，待询价确认 | ⚠️ 接触式充电板 + 趴下指令可自研，无官方回充服务/状态反馈 |
| 其他优点 | 深度相机/足端力/拓展坞齐全 | 高校采用多；IP 防护与做工口碑好 | IP54、负重 15kg、续航 4h+，更像准现场机 |
| 主要缺点 | 板载 Orin 跑不了 Jazzy（需外挂 x86）；不防水不防尘 | 社区先例少，遇问题无现成答案；若确无回充则影响功能集成验收 | 官方指南无雷达点云接口页/话题、无回充服务页；社区先例≈零；价格超验证机预算 |

**排除另两家的理由**：Lite3 贵约 3 万且回充无公开资料，零基础团队没有可抄的答案；As2 官方指南无雷达点云与回充接口、社区先例≈零，且价格超验证机预算。

> **复核注记（2026-11-30 起、2026-12-01 二次修正）**：上表 Lite3 列的旧表述已被云深处官方新页面取代（官方已有 ROS 2 开发者文档，Lite3 三个配置均写"自主充电 -""防护等级 /"）；As2 列已于 2026-12-01 按宇树官方开发指南与国内采购公告改为现表口径——二开与 Go2 同源，但无雷达点云/回充接口页、价格超预算。Lite3 行待同步项见 §12.6、§12.8。

## 4. 为什么是 EDU Plus，不是 X / AIR / PRO

| 档位 | 结论 | 关键事实 |
|---|---|---|
| AIR / PRO | **绝对不买** | 无官方二开权限 |
| X | 不买 | 8 核 CPU + 8000mAh（约 1–2h）、无 Orin、无深度相机、无足端力；官网规格表"高算力模组 ○"即不配拓展坞；二开标记"◕"半支持；无拓展坞 → 二维码回充做不到（只可手动放桩）。与 EDU 差价约 1.5–2 万，省这笔钱挡掉自动回充，不值 |
| EDU Standard（Nano 8GB/40 TOPS） | 不做验证机 | 算力不足以支撑后续板载推理；自动回充要求 NX 拓展坞 |
| **EDU Plus（NX 16GB/100 TOPS）** | **选定** | 完整 SDK；双千兆网口；深度相机、足端力标配；拓展坞 12V/3A + 5V/3A 对外供电，可接外挂算力与云台；二维码回充服务的前提 |

依据：`plan/index.md` §5 验证机行、§10-5（档位口径）、§9 风险 1。

## 5. 外接雷达：作用与不买的理由

### 5.1 官方用途（见 `research/hardware/charge.md`"外接雷达"一节）

1. **给宇树"SLAM 导航服务"供点云**。接在拓展坞 M8 导航接口（网口 + 12V/2A 专用供电）；该服务**只认宇树官方购入的 Mid-360 或 XT16**，配置要填雷达序列号，2025-09 服务更新加了序列号校验。
2. **给自研导航用**。自购雷达也能接这个接口，喂给我们自己的 SLAM（如 Point-LIO）。

附带能力：点云更密、帧率更高（Mid-360 典型 10 Hz，机身 L1 约 2.16 万点/s），3D 建图质量更好。

### 5.2 不买的理由

| # | 理由 | 依据 |
|---|---|---|
| 1 | 不采用宇树 SLAM 导航，雷达的官方用途不成立；该服务官方写明只面向教育科研、限静态室内 25m×25m、连续 ≤30 分钟 | `charge.md`"路线 B 的官方限制"与"结论"两节 |
| 2 | 机身雷达够用：Nav2 + slam_toolbox 直接吃 `rt/utlidar/cloud`；官方开源列表有仅用机身雷达 + IMU 的 Point-LIO 方案 | `charge.md`"机身自带雷达"一节 |
| 3 | 回充不需要雷达：回桩用机身雷达 + 我们的 Nav2，趴桩用前置相机识别二维码 | `charge.md`"回充方案"节 |
| 4 | 贵且贵的不是雷达：激光智能版 7–8 万 vs 智能版 4.5–5 万，差 2–3.5 万；Mid-360 2023 年上市价约 4 千元，差价买的是厂商导航算法与技术支持 | `charge.md`"价格"节 |
| 5 | 可后装：雷达是拓展坞选配件，有安装步骤；二期需要再买（自购雷达不能用于宇树服务） | `charge.md`"建议"节 |
| 6 | 少一个变量：首次 bring-up 少一套驱动、标定、时间同步问题 | 团队零机器人经验 |

### 5.3 什么时候该加回来

- 现场金属反光/玻璃严重，2D 建图频繁失败 → 需要 3D SLAM（Point-LIO / FAST-LIO）
- 场景超过 25m×25m，或要做楼梯/越障（2.5D 可通行性已列 P4）
- 客户要求 3D 建图或点云存档

此时应**单独购买 Mid-360 装拓展坞、算力跑外挂 x86**，而不是买"激光智能版"。

## 6. 为什么 P0 就买，不等仿真跑通

- **交期 4–6 周**，晚下单一天整体顺延一天；仿真与采购并行是既定打法。
- 团队首次 bring-up 本身需 2–4 周（`plan/index.md` §6.2 P1 参照），时间必须留在前期。
- 真机才能暴露的问题：时间戳对齐、DDS 拓扑、雷达型号与帧率、供电与载荷——仿真给不了。
- 验证机同时兼作开发/联调平台、测试机、演示机；进厂后转研发/演示机，不闲置。

## 7. 证据表

| 事实 | 等级 | 来源 | 日期 | 原文摘录或转述 | 置信度 |
|---|---|---|---|---|---|
| EDU 智能版渠道价 ¥44,999–49,999 | 【渠道】 | `plan/index.md` §5（ZOL/太平洋/同济采购预算等多源） | 2026-11-24 | "渠道价智能版 ¥44,999～49,999（2026 年降价后公开渠道出现 ¥44,999，待书面询价确认）" | 中（待书面确认） |
| 激光智能版 ¥69,999–79,999 | 【渠道】 | 同上 | 2026-11-24 | ZOL 挂 ¥69,999、太平洋产品库 ¥79,999；同济 2026-09 预算 ¥70,000 含 Mid-360 | 中 |
| EDU Plus = Orin NX 16GB（100 TOPS）；Standard = Nano 8GB（40 TOPS），拓展坞随 SKU 交付（手册写"可选配"） | 【官方】 | 官方手册与规格表（`plan` §5 引用） | 2026-11-24 | "EDU Standard=Orin Nano 8GB/40 TOPS、EDU Plus=Orin NX 16GB/100 TOPS" | 高（配置单为准） |
| X 无 Orin/深度相机/足端力，二开"◕"半支持，"高算力模组 ○" | 【官方】 | 宇树官网规格表（`plan` §5/§10-5） | 2026-11-24 | 官网规格表口径 | 高 |
| AIR/PRO 无官方二开权限 | 【官方】 | 宇树官网（`plan` §5） | 2026-11-24 | "绝不能买 AIR/PRO 做开发" | 高 |
| 二维码回充服务仅支持 NX 拓展坞 Go2，只用前置相机，不需要外接雷达 | 【官方】 | 宇树官方文档（`charge.md`"回充方式对比"表） | 2026-11-26 | 往 `/aruco_cmd` 发 `aruco_start`，`/aruco_state` 反馈 | 高 |
| 外接雷达只认官方购入 Mid-360/XT16，2025-09 起序列号校验 | 【官方】 | 《SLAM 导航服务接口》（`charge.md`"外接雷达"一节） | 2026-11-26 | 配置文件填雷达序列号 | 高 |
| SLAM 导航服务限教育科研、静态室内 25m×25m、连续 ≤30 分钟 | 【官方】 | 同上（`charge.md`"路线 B 的官方限制"） | 2026-11-26 | 官方文档原文 | 高 |
| 云深处 Lite3 激光版 8.6–8.9 万，回充资料未查到 | 【经销商/第三方】 | `purchase/index.md` §2.2 | 2026-11-26 | 同轮询价 | 中 |
| 交期 4–6 周 | 【渠道经验值】 | `purchase/index.md` §2.2、`plan` §5 | 2026-11-26 | "交期按 4–6 周估" | 中（待询价） |
| 国内"Go2 EDU 智能版"具备 100 TOPS 拓展坞（不含外接雷达），ZOL 经销商 2026-11-26 报 ￥48,014；"激光智能版"￥69,999，多一个 Mid-360 | 【经销商】 | ZOL 中关村商城经销商页 http://m.zol.com/shop_2196420/44506879.html 、http://m.zol.com/shop_186777/44506892.html （2026-11-26 curl 直取） | 2026-11-26 | 智能版："具备100Tops算力的拓展坞，含AI算法及技术支持"；激光智能版另写"具备3D 激光雷达览沃Mid-360" | 中（同一平台两家经销商，待书面询价） |
| 100 TOPS 对应 Orin NX 16GB 拓展坞，40 TOPS 对应 Orin Nano 8GB | 【官方】 | 宇树《拓展坞配置》 https://support.unitree.com/home/zh/developer/module_update （2026-11-26 curl 直取 CDN 正文） | 2026-11-26 | Jetson Orin NX 16GB：100 TOPS；Jetson Orin Nano 8GB：40 TOPS | 高 |
| 版本名因渠道而异：欧洲经销商四版本为 EDU STANDARD（40 TOPS）/ EDU SMART（100 TOPS）/ EDU PLUS（含 Mid-360）/ EDU ULTIMATE（含 XT16）；美国经销商称 NX 版为 EDU Plus、Nano 版为 EDU Standard | 【经销商】 | Generation Robots https://www.generationrobots.com/en/404127-go2-quadruped-robot-edu-plus.html ；K-Robotics 买家指南 https://www.k-robotic.com/blogs/product-support/unitree-go2-buyer-guide （2026-11-26 curl 直取） | 2026-11-26 | 四版本算力依次为 40 / 100 / 100 / 100 TOPS；K-Robotics："EDU Plus · $13,205，NVIDIA Orin NX · 100 TOPS" | 中（询价按配置写，不按版本名） |

## 8. 冲突与未确认

**已确认**

- 档位：EDU Plus（NX 拓展坞），不含外接雷达（2026-11-26）。
- 回充路径与雷达无关（官方三页确认，见 `charge.md`）。
- 充电桩随验证机采购。

**冲突**

- 已解决：`plan` v1.9 曾把"EDU Plus + Mid-360/XT16 + 充电桩"写成锁定配置（理由"自主回充只有这个配置支持"），v1.10 起改为"回充不需要外接雷达"，v1.11/1.12 沿用。
- 待观察：机身雷达命名混乱——官方回充指南叫 L1，现产产品页写 L2；型号与帧率以到货 `ros2 topic hz` 实测为准（`plan` §10-16）。

**未确认**

1. 国内正式报价与配置单（渠道价来自 ZOL 经销商页）——待书面询价；版本名按渠道写清，询价按配置写（Orin NX 16GB 拓展坞、不含外接雷达）。
2. 交期（4–6 周为渠道经验值）——待询价确认。
3. 随机是否含 9A 快充、充电桩是否随附 L1 回充标定板——待询价（见 `purchase/index.md` §2.4）。
4. 深度相机型号（官方《关于 Go2》写型号 D435i，配置表列 ●；经销商手册标 Optional）——以配置单为准。

## 9. 对项目的影响

- **采购**：批次一按 5–6 万元预留（国内"智能版"渠道价 4.5–5 万元），T+0 下单（`purchase/index.md` §2.2）。
- **技术**：板载 Orin（JP5.1.1/20.04）不跑 Jazzy，导航全栈由外挂 x86 承担（`research/hardware/computing_platform.md`）。
- **验收**：到货需实测 `/utlidar/cloud`、`/utlidar/robot_odom`、`/api/sport/request`、雷达型号与帧率、拓展坞 NX 版与二维码回充（`purchase/index.md` §五）。
- **合同**：二开范围、SDK/固件版本、话题清单、拓展坞 NX 版、对外供电、备件维保、不防水不防尘的免责条款。

## 10. 建议

| 建议 | 状态 | 日期 |
|---|---|---|
| 验证机 Go2 EDU Plus（NX 拓展坞），不含外接雷达 | **已采纳** | 2026-11-26 |
| 充电桩随验证机同单采购 | **已采纳** | 2026-11-26 |
| Lite3、As2 同轮书面询价，答复有重大变化再评估 | 待执行 | — |
| 二期如需 3D 建图或越障，再买 Mid-360 后装 | 待触发 | — |

## 11. 来源

**官方**

- 宇树官网规格表、官方手册、《附加设备》接口文档（`plan` §5、§10-5、§10-19 引用）。
- 宇树《SLAM 导航服务接口》《回充指南》、二维码回充服务文档（`charge.md` 引用）。

**渠道**

- `purchase/index.md` §2.2 三方比价（宇树官方销售、云深处官方/授权经销商，2026-11 同轮询价）。
- `plan/index.md` §5 价格检索（ZOL、太平洋产品库、同济 2026-09 采购预算，2026-11-24）。

**项目内部**

- `research/hardware/charge.md`（回充与雷达的定案依据）。

## 12. 2026-11-30 复核：结合主流技术与团队实际的再论证

> **用途**：回答"为什么验证机一定要选 Go2 EDU"——对照 2026-11 机器人开发的主流做法与团队实际情况，重新论证 §1 的定案，并记录当日复核发现的过时表述。
> **定案不变**：Go2 EDU Plus（NX 拓展坞）、不含外接雷达、充电桩同单采购。
> **检索日期**：2026-11-30。价格仍以书面询价为准。

### 12.1 结论

1. **"一定"的含义要说准**：在五条已定约束下，Go2 EDU Plus 是本次对照范围内唯一全部满足的机型。换机型不是不能开发，而是团队要多承担一类新风险：回充自己做、遇问题没有现成答案，或者超出预算。
2. **主流技术**：2026-11 四足应用开发的主流路径是"厂商固件闭环运动控制 → DDS/ROS 2 接口 → Nav2 导航 → 上层 Python 与业务"。Go2 EDU 在每一环都有宇树官方接口，并被 Nav2 官方收录。
3. **团队实际**：5 人、零机器人经验、研发以 Python 起步、无硬件与结构能力、周期 6–8 个月。最缺的是现成答案和不用自己造的接口，Go2 的存量最大。
4. **代价是真实的**：板载系统旧、宇树未测 Jazzy、DDS 拓扑有坑、回充服务闭源且成功率待实测、不防水不防尘。
5. **复核结果**：定案不变。As2 EDU 的配置已由宇树官方文档明确，Lite3 官方规格无自主充电；本文 §3、§7 与 `purchase/index.md` §2.2 的候选对比内容有多处表述待同步（逐处见 12.8）。

### 12.2 约束推导：怎么收敛到它

| 约束 | 依据 | 淘汰了谁 |
|---|---|---|
| 必须能完整二开（SDK + ROS 2） | §2；`plan/index.md` §5 | Go2 Air / Pro：宇树官方规格表"二次开发：无" |
| 自动回充属必须档，且对接要能由程序触发 | `plan/index.md` §6.2 P2；`plan/index_v2.md` §2.3 | Go2 X（无拓展坞，回充服务仅支持 NX 拓展坞）；EDU Standard（Nano 版不在支持范围，`research/hardware/charge.md`"对我们项目的影响"节）；Lite3（官方规格"自主充电：-"）；As2（有充电板，未见程序对接服务文档） |
| 验证机预算 5–6 万元 | `purchase/index.md` §2.2 | A2（整机经销商价 ¥129,900，`research/hardware/production.md` §8 #14；2026-12-01 起定为现场机）；B2（海外 €49,000 不含税，同表 #15） |
| 零基础团队需要可抄的答案 | `plan/index.md` §1 | 社区存量小的新机型（As2、Lite3） |
| 量产机改造阶段换现场机 A2 标准版，接口要能迁 | `research/hardware/production.md` §7.3 | 他厂机型（A2、B2 与 Go2 同用 Unitree SDK2） |

五条都通过的只剩 Go2 EDU 的 NX 版。"Go2 EDU"有两种拓展坞（Orin Nano 8GB 与 Orin NX 16GB），本项目定的是 NX 版，国内渠道多称"智能版"或"EDU Plus"（版本名差异见 §7 证据表）。

### 12.3 主流技术对照

| 环节 | 2026-11 的主流做法与出处 | Go2 EDU Plus 的匹配 | 对团队的意义 |
|---|---|---|---|
| 中间件 | DDS + ROS 2。Jazzy 支持到 2029-05-31，Humble 到 2027-05-31，Lyrical 到 2031-05-31（endoflife.date，2026-11-30） | 机内各模块本来就走 DDS，IDL 兼容 ROS 2，EDU 版可经 DDS 或 ROS 2 调用（宇树《架构说明》） | 不经厂商驱动转发就能拿到状态与点云 |
| 导航 | Nav2 + slam_toolbox；智能体编排叠在 Nav2、MoveIt 2 之上（ROSCon 2026 报道） | Nav2 官网 Robots Using 收录"Unitree Go2 Quadruped"；足式机器人中只检出 Go2 与 G1 | 四足里有 Nav2 官方背书 |
| 运动控制 | 厂商固件内闭环（强化学习），应用层只发速度（宇树 unitree_rl_gym 支持 Go2） | 高层运动服务收 vx、vy、vyaw，有 Python 例程 | 不碰步态，与"不自研步态"一致 |
| 仿真 | Gazebo Harmonic、MuJoCo、Isaac Sim/Isaac Lab 并用，宇树与云深处官方都提供 | unitree_mujoco 可直接接入 unitree_sdk2、unitree_ros2、unitree_sdk2_python 程序；社区 quadruped_ros2_control 默认分支为 Jazzy | 仿真先行有现成模型 |
| 开发语言 | 应用层有 Python 入口（官方 Python SDK、社区 Python 全栈项目） | 官方 unitree_sdk2_python；社区 go2_ros2_sdk 纯 Python，已含 slam_toolbox 与 Nav2 | Python 入门能上手 |
| AI 层 | 读表用检测/OCR；VLA 与世界模型属前沿，数据需求大、泛化受限（ROSCon 2026 报道，单一信息源） | NX 100 TOPS 留作后续 TensorRT 提速 | 选型不必为"具身大模型"付溢价（推断） |
| 自动回充 | 行业机写"选配"（宇树 B2、云深处山猫 M20 系列官网） | 二维码回充服务：`/aruco_cmd` 触发、`/aruco_state` 反馈，只用前置相机 | 最后一段对接不用自研 |

### 12.4 团队实际对照

| 团队情况 | 对选型的要求 | Go2 EDU Plus 怎么满足 |
|---|---|---|
| 零机器人经验（`plan/index.md` §1） | 遇到问题有现成答案 | 宇树 Go2 开发指南 8 个一级条目、约 50 个页面（目录统计，2026-11-30）；Nav2 收录；社区全栈项目 |
| 无硬件与结构能力（`research/hardware/production.md` §4） | 供电、网口、对接都现成 | 拓展坞双千兆网口、12V/3A 与 5V/3A 对外供电（§4）；回充服务由官方提供 |
| 研发以 Python 起步（`plan/index.md` §7、§8.1） | 接口有 Python 版 | 官方 Python SDK 与社区 Python 全栈先例 |
| 周期 6–8 个月，立项即下单（`plan/index_v2.md` §1；`AGENTS.md` §5） | 成熟、在售、交期可控 | 宇树官网 2026-11-30 仍列 Go2 在售；交期按 4–6 周估（渠道经验值，待询价） |
| 量产机改造阶段换现场机 A2 标准版（`plan/index.md` §6.2 P3） | 接口能迁 | A2 与 Go2 同用 Unitree SDK2（C++/Python/ROS 2，A2《快速开发》，2026-12-01）；点云与里程计话题不同，适配层要改 |

### 12.5 选它的代价

| # | 代价 | 依据 | 现有应对 |
|---|---|---|---|
| 1 | 板载系统旧：拓展坞为 Ubuntu 20.04，Jazzy 无 20.04 二进制 | 宇树《里程计服务接口》视觉里程计一节写明 host 为"orin nx + ubuntu20.04 + ros1 noetic"；`plan/index.md` §10-19 | 外挂 x86 跑 Jazzy 与首版推理（`research/hardware/computing_platform.md` §1） |
| 2 | 宇树未测 Jazzy：unitree_ros2 测试矩阵只有 Ubuntu 20.04/Foxy、22.04/Humble | 宇树《ROS2 服务接口》"环境配置" | `plan/index.md` §9 风险 3；社区项目已有 Jazzy 分支 |
| 3 | DDS 拓扑：宇树警告 unitree_sdk2 与 ROS 2 环境有二进制冲突；社区 quadruped_ros2_control 建议改用 Fast DDS 规避 | 宇树《ROS2 服务接口》警告框；该仓库 README | `plan/index.md` §9 风险 3、§10-11；P1 实测 |
| 4 | 固件会漂移：社区记录固件 v1.1.7 下关节状态降到约 1 Hz，1.1.15 起 WebRTC 握手改为每机密钥 | go2_ros2_sdk README | 合同锁定固件与 SDK 版本（`purchase/index.md` §五第 1 条） |
| 5 | 回充服务闭源：绑定拓展坞自带 SDK，升级 SDK 或刷机即失效；成功率待实测 | 宇树《二维码回充服务》第 6 节；`research/hardware/charge.md`"对我们项目的影响"节 | 到货实测；兜底为 Nav2 到桩前固定点后趴下，或人工放桩 |
| 6 | 不防水不防尘，只能用于办公区 | 宇树官方手册（`plan/index.md` §5） | 量产机改造阶段换现场机 A2 标准版（IP56） |

### 12.6 备选边界：什么情况下可以不选它

| 情形 | 可考虑 | 前提与阻碍 |
|---|---|---|
| 想用同厂更新的一代 | 宇树 As2 EDU（2026 新品，约 20 kg） | 官方规格已明确：二次开发"支持"，高算力拓展坞"多品牌型号可选 Orin NX等"，工业级 64～128 线激光雷达，充电板"有"，IP54；二开与 Go2 同源（unitree_sdk2/unitree_sdk2_python/unitree_ros2），有里程计话题 `rt/odommodestate` 与趴下指令 `StandDown()`。阻碍：官方指南无雷达点云接口页/话题、无回充服务页、无独立 ROS 2/Python/SLAM 导航接口页；Nav2 未收录；国内约 8.5–9.7 万（2026-09～11 高校采购公告口径，待询价），超验证机预算约 3.5–4 万。国内价不高于 Go2 EDU Plus、回充可由程序触发、团队接受当首批用户，三条都满足才值得换 |
| 想用他厂科研机 | 云深处绝影 Lite3 | 官方规格三个配置均写"自主充电 -"与"防护等级 /"；感知主机为 Jetson Xavier NX；持续运行负载 2.5–4 kg；空载续航约 1.5–2 h；渠道价 8.6–8.9 万（2026-11-26 口径，见 §7）。自动回充必须档直接不满足 |
| 预算放宽 | 宇树 A2 | 标配 x86 i7 用户开发单元、IP56、二次开发"支持"。海外经销商 €31,200 含税起，数倍于验证机预算；未纳入既有比价。用户开发单元出厂系统版本未核，能否直接装 Ubuntu 24.04 待确认 |
| 只想先学 Nav2 | 仿真，或轮式开发平台 | 验证不了四足特有的话题、载荷与回充 |
| 想省钱 | Go2 X | 官方"二次开发：基础支持"，且放弃自动回充，与已定必须档冲突；不建议 |

### 12.7 证据表（2026-11-30 检索；2026-12-01 补 As2 国内价与接口口径）

宇树文档站为单页应用，正文自 CDN 直取；下表"宇树"各行的页面日期以目录显示的更新时间为准。

| 事实 | 等级 | 来源 | 日期 | 原文摘录或转述 | 置信度 |
|---|---|---|---|---|---|
| Go2 四档规格：二次开发 Air 无、Pro 无、X 基础支持、EDU 支持；高算力模组仅 EDU 选配 NVIDIA Jetson Orin（40–100 TOPS）；深度相机、足端力传感器仅 EDU 有；充电桩回充 X、EDU 支持；EDU 电池 15000 mAh、续航约 2–4 h、快充 33.6V 9A；保修 1 年 | 【官方】 | 宇树《关于 Go2》 https://support.unitree.com/home/zh/developer/about_Go2 （目录显示 2026-08-03 更新） | 2026-11-30 | 规格表原文 | 高 |
| Go2 各模块间通信用 DDS，"DDS IDL 兼容 ROS2（需要选择适配的RMW），EDU 版本可以通过 DDS 或 ROS2 调用接口"；开发接口为 DDS（C++、Python）、ROS2、GST（仅图传） | 【官方】 | 宇树《SDK 概述》及"架构说明" https://support.unitree.com/home/zh/developer/SDK_Concepts | 2026-11-30 | 原文摘录 | 高 |
| 官方 Python SDK unitree_sdk2_python：依赖 python≥3.8、cyclonedds==0.10.2；含 Go2 高层运动、底层控制、前置摄像头、避障开关等例程 | 【官方】 | 宇树《Python 服务接口》 https://support.unitree.com/home/zh/developer/Python | 2026-11-30 | 例程 `go2_sport_client.py` 等 | 高 |
| unitree_sdk2 支持 Go2、B2、H1；ROS 2 可用自带 msg 直接与 Go2、B2、H1 通信；"Unitree SDK2与ROS2环境存在二进制冲突"；测试过的系统为 Ubuntu 20.04/Foxy、22.04/Humble；Go2 使用 CycloneDDS 0.10.2 | 【官方】 | 宇树《ROS2 服务接口》 https://support.unitree.com/home/zh/developer/ROS2_service （目录显示 2026-04-01 更新） | 2026-11-30 | 原文摘录 | 高 |
| 二维码回充服务仅支持带 NX 拓展坞的 Go2，仅用前置相机，头部距二维码不超过 1.5 m；`/aruco_cmd` 发 `aruco_start` 触发，`/aruco_state` 反馈 arrive、success、failed，最多重试三次；升级拓展坞 SDK 会导致回充程序无法运行 | 【官方】 | 宇树《二维码回充服务》 https://support.unitree.com/home/zh/developer/Aruco_Recharge | 2026-11-30 | 原文摘录 | 高 |
| 拓展坞：Orin Nano 8GB 为 40 TOPS、Orin NX 16GB 为 100 TOPS；拓展坞 IP 192.168.123.18；模块更新含 2025-06-06 里程计服务、2025-09-02 SLAM 服务（增加序列号校验）、2026-04-01 适配 Mid360s | 【官方】 | 宇树《拓展坞配置》 https://support.unitree.com/home/zh/developer/module_update | 2026-11-30 | 原文摘录 | 高 |
| Go2 里程计接口：读高层状态取位姿，软件版本 >V1.1.6 见《运控服务接口 V2.0》的 `position()`，≤V1.1.6 见《AI 运动服务接口》；视觉里程计一节的 host 为"Nvidia orin nx + ubuntu20.04 + ros1 noetic" | 【官方】 | 宇树《里程计服务接口》 https://support.unitree.com/home/zh/developer/Odometer_service | 2026-11-30 | 原文摘录 | 高 |
| 里程计、LiDAR 两个服务接口页均未出现 `/utlidar/robot_odom` 字样 | 【官方】 | 同上；宇树《LiDAR 服务接口》 https://support.unitree.com/home/zh/developer/LiDAR_service （对 CDN 正文做字符串检索） | 2026-11-30 | 检索结果 0 处 | 中（该话题可能出自固件或拓展坞模块，以到货实测为准） |
| B2 开发套件同为 unitree_sdk2，接口经 DDS 或 ROS 2 调用；B2 里程计话题为 `rt/odommodestate`（500 Hz）与 `rt/lf/odommodestate`（20 Hz），例程引用 `unitree/idl/go2/SportModeState_.hpp` | 【官方】 | 宇树 B2《SDK 概述》《里程计服务接口》 https://support.unitree.com/home/zh/B2_developer/Odometer%20Service%20Interface | 2026-11-30 | 原文摘录 | 高 |
| 宇树开源列表：unitree_sdk2（Go2、B2、H1）、unitree_ros2（Go2、B2，接口类型与 unitree_sdk2 一致）、unitree_sdk2_python（Go2、B2、H1、G1）、unitree_mujoco（可接入 sdk2、ros2、python 程序）、unitree_rl_gym（Go2、H1、H1_2、G1） | 【官方】 | 宇树官网"官方开源" https://www.unitree.com/cn/mobile/opensource | 2026-11-30 | 原文摘录 | 高 |
| 宇树中文官网仍列 Go2 在售：Air ¥9997、Pro ¥18600、X ¥29999（含税），EDU"联系销售" | 【官方】 | 宇树官网 https://www.unitree.com/cn/go2 | 2026-11-30 | 页面售价 | 高（EDU 价格待询价） |
| As2 规格：二次开发 Air、Pro 不支持，X、EDU 支持；高算力拓展坞仅 EDU（"多品牌型号可选 Orin NX等"）；充电板 X、EDU 有；Pro、X、EDU 为 IP54，配"工业级64~128线激光雷达"；带电池约 20 kg；X、EDU 持续行走负载约 15 kg、空载续航 4 h 以上 | 【官方】 | 宇树《关于As2》 https://support.unitree.com/home/zh/AS2_SDK_Development_Guide/about_as2 （目录显示 2026-11-30 更新） | 2026-11-30 | 规格表原文 | 高 |
| As2 开发者指南：开发套件为 unitree_sdk2（C++），《获取SDK与开发资源》另列 unitree_sdk2_python 与 unitree_ros2；架构说明写"EDU 版本可以通过 DDS 或 ROS2 调用接口"，开发接口为 DDS（C++ 及 Python）、ROS2、GST；DDS 常用 TOPIC 列表含里程计话题 `rt/odommodestate`（消息类型套用 go2/A2 模板）与底层状态、机身 IMU，但**无雷达点云话题**；服务接口目录无回充、里程计、SLAM 导航、ROS 2、Python、雷达的独立接口页 | 【官方】 | 宇树 As2 SDK 开发指南目录及《获取SDK与开发资源》《SDK概述》《软件架构说明》《DDS通信接口》《高层运动服务接口》《接触式充电板使用说明》 https://support.unitree.com/home/zh/AS2_SDK_Development_Guide/sdk_overview | 2026-12-01 | 目录与原文转述 | 高（"无接口页/话题"以 2026-12-01 目录为准） |
| As2 EDU 海外经销商挂牌 $9,500 与 $10,132（不含税）；两家对拓展坞是标配还是选配说法不一 | 【经销商】 | GlobalDroneHQ 价格指南 https://globaldronehq.com/blogs/guides/unitree-robot-price-guide-2026 ；Sonny Robotics 商品页 https://sonnyrobotics.com/products/unitree-as2-edu （仅搜索摘要，原页未打开） | 2026-11-30 | 搜索摘要 | 低—中（待询价） |
| As2 EDU 国内高校采购公告口径（2026-09～11）：深圳大学 As2 Edu 旗舰版 ¥85,499、As2-W Edu 旗舰版 ¥92,499；中山大学 As2-W Edu 激光智能版中标 ¥85,900；中南大学 As2 Edu 旗舰版-A（含 R1-7a 机械臂）成交 ¥97,800；武汉大学/同济大学 As2-W Edu 激光智能版预算 ¥86,999 | 【采购公告】 | 深圳大学竞价结果 https://www.qianlima.com/bid-621253640.html ；中山大学中标通知 https://m.yfbzb.com/winbid/detail/20261008_636322831.html ；中南大学结果公告 https://hunan.jianyu360.cn/jybx/20261110_261109102200900.html ；武汉大学分散采购备案 https://zb.whu.edu.cn/info/1027/143101.htm | 2026-12-01 | 采购公告/中标价 | 中（采购口径，非官方裸机报价，待宇树询价） |
| A2：标配 8 核 CPU（平台功能）+ Intel Core i7（用户开发）；IP56；二次开发"支持"；持续行走负载约 25 kg；海外经销商 €31,200 含税起 | 【官方+经销商】 | 宇树《关于A2》（2026-11-30 curl 直取 CDN 正文）；A2 价格引自 `research/hardware/production.md` §8（2026-11-26） | 2026-11-30 | 原文摘录 | 高（价格待询价） |
| Lite3 规格：三个配置的"自主充电"均为"-"、"防护等级"均为"/"；后两个配置算力为八核处理器 + NVIDIA Jetson Xavier NX、深度相机 ×1；持续运行负载 4 kg 或 2.5 kg；空载续航约 1.5–2 h | 【官方】 | 云深处官网绝影 Lite3 页 https://www.deeprobotics.cn/products/detail/7.html | 2026-11-30 | 规格表原文 | 高（页面注明以合同与交付实物为准） |
| Lite3 开发者文档：运动主机 RK3588，感知主机 Jetson Xavier NX（Pro/LiDAR）；ROS2 定位与导航示例用 hdl_localization + bt_navigator，另有 ROS 1 示例（move_base）；开源项目含 ROS 2 消息定义、基于 Isaac Lab 的运控训练、ROS 2 部署；视频教程含"ROS 2 迁移与模块化 SDK" | 【官方】 | 云深处开发者中心 https://developer.deeprobotics.cn/docs/lite3/ | 2026-11-30 | 目录与原文转述 | 高 |
| Nav2 官网 Robots Using 页含"Unitree Go2 Quadruped"与"Unitree G1 Humanoid"；Spot、ANYbot、Deep Robotics、Lite3、CyberDog 未检出 | 【官方】 | Nav2 文档 https://docs.nav2.org/rolling/robots_using/ （按页面图片 alt 文本检索） | 2026-11-30 | alt 文本 | 高 |
| ROS 2 支持期：Jazzy 2024-05-23 发布、2029-05-31 停服；Humble 2027-05-31 停服；Lyrical 2026-05-22 发布、2031-05-31 停服 | 【第三方汇总】 | endoflife.date https://endoflife.date/ros-2 （接口直取） | 2026-11-30 | 数据表 | 高 |
| ROSCon 2026：智能体方案"makes use of the existing ROS 2 stack, and uses agentic AI to interact with ROS 2 functionality such as MoveIt 2 and Nav2"；VLA 的主要挑战是泛化，"the field appears to need more and more data"；NVIDIA 称高精度接触任务上强化学习仍优于 VLA | 【第三方】 | Hackster.io ROSCon 2026 报道 https://www.hackster.io/news/roscon-2026-turtles-in-toronto-3238e00c0882 | 2026-11-30 | 原文摘录（单一信息源，作者个人参会记录） | 中 |
| go2_ros2_sdk：非官方 ROS 2 SDK，面向 Go2 AIR/PRO/EDU，支持 WebRTC 与 CycloneDDS 两种连接，路线图含 slam_toolbox 与 nav2；测试矩阵为 Ubuntu 22.04 的 iron、humble、rolling；BSD-2 许可；README 记录固件 v1.1.7 下关节状态约 1 Hz，1.1.15 起改用每机 AES-128 密钥 | 【第三方】 | https://github.com/abizovnuralem/go2_ros2_sdk README | 2026-11-30 | 原文摘录 | 高（项目自述） |
| quadruped_ros2_control：默认分支基于 ROS 2 Jazzy，2025-03-30 加入真机 Go2 支持，支持 Gazebo Harmonic、MuJoCo、Isaac Sim；README 警告 CycloneDDS RMW 与 unitree_sdk2 冲突，建议改用 Fast DDS | 【第三方】 | https://github.com/legubiao/quadruped_ros2_control README | 2026-11-30 | 原文摘录 | 高（项目自述） |
| 行业机的自主充电写"选配"：宇树 B2"也支持自主充电解决方案(选配)"；云深处山猫 M20 系列"自主回充（选配）" | 【官方】 | B2 引自 `research/hardware/production.md` §8（2026-11-26）；云深处官网 https://www.deeprobotics.cn/products/detail/1.html （2026-11-30） | 2026-11-30 | 原文摘录 | 高 |

### 12.8 冲突与未确认

**已确认**

- 定案不变：Go2 EDU Plus（NX 拓展坞）、不含外接雷达、充电桩同单（2026-11-26 定案，2026-11-30 复核）。
- 在本次对照范围内，Go2 EDU Plus 是同时满足"完整二开、程序可触发的自动回充、5–6 万预算、有可抄答案、可迁现场机 A2"的机型。

**冲突：对既有说法的更正**（本次未改原文，待同步；定案不受影响）

| # | 位置 | 原说法 | 2026-11-30 新口径 |
|---|---|---|---|
| 1 | 本文 §3"二开与生态"行 Lite3 格；`purchase/index.md` §2.2 同表 | Lite3 "ROS2 细节与集成先例查不到公开佐证" | 云深处已有官方开发者文档，含 ROS 2 迁移教程、ROS 2 消息定义、定位导航 ROS 2 示例 |
| 2 | 本文 §3"自动回充"行 Lite3 格、§7 证据表 Lite3 行；`purchase/index.md` §2.2 同表 | "未查到公开的充电桩/回充资料""回充资料未查到" | 官方规格三个配置均写"自主充电 -" |
| 3 | 本文 §3"其他优点"行 Lite3 格；`purchase/index.md` §2.2 同表 | "IP 防护与做工口碑好" | 官方规格三个配置均写"防护等级 /" |
| 4 | 本文 §3"主要缺点"行 Lite3 格；`purchase/index.md` §2.2 同表 | "社区先例少，遇问题无现成答案；若确无回充则影响功能集成验收"（部分过时） | 官方规格已写明无自主充电，"若确无回充"已成事实；官方开发者文档提供了部分现成答案 |
| 5 | 本文 §3"自动回充"行与"主要缺点"行的 As2 格；`purchase/index.md` §2.2 同表 | "待询价确认""EDU 版算力/雷达/回充配置不明，信息全靠询价" | 配置已见官方文档（2026-12-01 已改 §3 表：二开与 Go2 同源、无雷达点云/回充接口页、国内约 8.5–9.7 万超预算）；未知项剩国内官方裸机价与回充能否程序触发（现判断为需自研） |
| 6 | 本文 §3 表下"排除另两家的理由"一句 | "Lite3 贵约 3 万且回充无公开资料""As2 是新机，二开配置全靠询价" | 淘汰理由应改为（2026-12-01 已改 §3）：Lite3 官方规格无自主充电，负载与续航偏低，渠道价约为 Go2 EDU 智能版的 1.7–2 倍（按渠道价推算）；As2 官方指南无雷达点云与回充接口、社区先例≈零、价格超验证机预算 |

**与本节结论相关的其他待同步项**（不在本文，未改动，列出备查）

| # | 位置 | 现状 | 建议 |
|---|---|---|---|
| 7 | `plan/index.md` §11 的 Nav2 Robots Using 条目 | 链接路径为 `/robots_using/`，2026-11-30 实测返回 404 | 改用 `/rolling/robots_using/` |
| 8 | `plan/index.md` §3 里程计行、§6.2 P0；`purchase/index.md` §五第 3 条 | §3 里程计行只列 `/utlidar/robot_odom` 为首选；P0 与 §五第 3 条的到货验收只测该话题 | 并列测高层状态 `position()`（宇树《里程计服务接口》当前口径） |
| 9 | `plan/index.md` §3 中间件行 | 机器人侧进程切 rmw_cyclonedds_cpp；社区 quadruped_ros2_control 的建议相反（改用 Fast DDS 规避冲突） | 属 `plan/index.md` §9 风险 3 的旁证，以 P1 实测为准 |
| 10 | `research/hardware/production.md` §7.3 | （2026-12-01 已处理）原文写"机型专属接口（话题名、SDK、运动指令）需重做"，注"B2 接口不同" | production.md 已按现场机 A2 标准版重写：A2 与 Go2 同用 Unitree SDK2，点云与里程计话题不同，适配层要改、参数要重测 |

**未确认**

1. Go2 EDU Plus 国内正式报价与交期（4–6 周为渠道经验值）——待询价。
2. As2 EDU 国内官方裸机价（采购公告约 8.5–9.7 万多为高配/轮足口径，裸四足 + 100 TOPS 拓展坞价待询价）；雷达点云话题名、拓展坞 OS/JetPack 版本——待询价、待确认。
3. A2 国内报价；用户开发单元出厂系统版本——待询价、待确认。
4. Go2 EDU 的供货与支持年限（As2 已上市；Go2 的上市时间本文未另行核验）——待询价、待核。
5. 回充成功率、到桩前定位精度——待实测（同 `plan/index.md` §10-20、`research/hardware/charge.md` 第九、十一节）。
6. `/utlidar/robot_odom` 在交付机上的可用性，以及高层状态 `position()` 能否满足导航定位精度——待实测。
7. 小米 CyberDog、Boston Dynamics Spot、行业整机（X30、七腾等）未做同轮比价，本文不对它们下结论。

### 12.9 对项目的影响

- **技术**：与 `plan/index.md` §3、§10-19 一致——外挂 x86 跑 Jazzy 与首版推理，板载 Orin 不动；DDS 拓扑在 P1 实测（`plan/index.md` §9 风险 3）。
- **采购**：`purchase/index.md` §2.2 的推荐不变；同轮书面询价建议增加 As2 EDU 与 A2。
- **验收**：`purchase/index.md` §五第 3 条的话题实测项，建议并列测高层状态 `position()`。
- **合同**：固件与 SDK 版本锁定后是否关闭自动 OTA，待定（Go2 规格表写"智能OTA升级：有"；关闭与否是推断，未实测）。

### 12.10 建议

| 建议 | 状态 | 日期 |
|---|---|---|
| 验证机维持 Go2 EDU Plus（NX 拓展坞）、不含外接雷达、充电桩同单 | 已采纳（2026-11-26 定案，本次复核不变） | 2026-11-30 |
| As2 EDU、A2 与 Lite3 一并纳入同轮书面询价 | 待确认 | 2026-11-30 |
| 到货验收并列测高层状态 `position()` 与 `/utlidar/robot_odom` | 待确认 | 2026-11-30 |
| 询价时确认 Go2 EDU 的供货与支持年限 | 待确认 | 2026-11-30 |
| 固件锁定后不自动 OTA（推断，未实测） | 待确认 | 2026-11-30 |
| 同步本文 §3、§7 与 `purchase/index.md` §2.2 的过时表述（12.8 第 1–6 项） | 待确认（需另行确认范围） | 2026-11-30 |
| 同步 `plan/index.md` 的三处与 `research/hardware/production.md` §7.3（12.8 第 7–10 项） | 待确认 | 2026-11-30 |

### 12.11 本次新增来源

**官方**

- 宇树文档站（support.unitree.com）：Go2、As2、B2 开发指南，页面地址见 12.7；正文自 doc-cdn.unitree.com 直取。
- 宇树官网：Go2 产品页（在售与价格）、"官方开源"列表。
- 云深处官网（绝影 Lite3、山猫 M20 系列产品页）与云深处开发者中心（Lite3 开发资源）。
- Nav2 文档 Robots Using 页。

**第三方**

- go2_ros2_sdk、quadruped_ros2_control 两个 GitHub 仓库的 README（经 webReader 抓取）。
- Hackster.io 的 ROSCon 2026 报道；endoflife.date 的 ROS 2 数据。

**经销商**

- As2 EDU 海外挂牌价：GlobalDroneHQ、Sonny Robotics，仅搜索摘要。
- A2 欧元挂牌价：引自 `research/hardware/production.md` §8（Generation Robots，2026-11-26）。

**联网核验说明**

- 宇树文档目录接口需带浏览器 User-Agent 才返回 JSON，否则返回页面空壳。
- Nav2 Robots Using 的可用路径为 `/rolling/robots_using/`。

---

## 13. 2026-11-30 补充：对照千元级/自组装教学机器人的必要性边界

> **用途**：回答"能不能用千元级/自组装的教学机器人替代 Go2 EDU 做验证机"——对照团队提出的四类廉价机器人，厘清哪些门槛是"有/无"而非"好/差"，并记录两条可成立的替代与三个真正的降本杠杆。
> **定案不变**：Go2 EDU Plus（NX 拓展坞）、不含外接雷达、充电桩同单采购。
> **检索日期**：2026-11-30。廉价机器人参数以各自厂商/页面为准（PuppyPi 页面自标 AI 生成，待以幻尔官方核实）。

### 13.1 结论

1. **定案不变，并补齐"便宜替代"的边界**：对照四类千元级/自组装机器人（树莓派5 轮式车、Waveshare HexArth / WaveGo、幻尔 PuppyPi Pro），它们在**载荷（最大 200g–1kg，需背 2kg 级云台/算力）、无 3D 雷达（只有 2D TOF 或无雷达）、无自动回充**三项硬门槛上全部不满足；另无 IP 防护、无板载算力（跑不了 TensorRT/OCR）——不能替代 Go2 EDU 做验证机。
2. **两条"便宜替代"只有一条成立**：**云台可替代**（`plan/index.md` §6.2 已写"机身相机够用则缓买"，可用固定相机 + 廉价舵机云台，省 3–4 千）；**3D 雷达不可"单独替代"**——它随 Go2 一体交付、无独立价签，"替代"它等于换便宜机器人，又回到载荷/回充/二开门槛。
3. **"支持二次开发" ≠ 具备我们需要的物理能力**：千元级教学机的二开开的是串口/舵机/2D ROS1 SLAM（Gmapping/Karto），开不出载荷、3D 雷达、回充、ROS 2 生态；照它做 = 把运动控制 + 驱动 + 导航接入揽回自研，正是 `plan/index.md` §2 否掉的路径（团队无机械/电控/算法储备）。
4. **真正能降一个量级成本的是三个决策，不是换更便宜教学机**：砍回充 → Go2 X（省约 2 万）；四足 → 工业轮式底盘（省一个量级）；仿真先行、实机延后（现金流后置，不省总额）。

### 13.2 候选对照（四台千元级/自组装机器人）

| 候选 | 形态/驱动 | 载荷 | 雷达 | 回充 | ROS/二开 | 算力 | 价格 |
|---|---|---|---|---|---|---|---|
| 树莓派5 轮式车（CSDN 教程） | 轮式差速，N20 电机 + TB6612，ESP32 下位机 | 未标注（玩具级） | RPLIDAR A1M8（2D） | 无 | ROS2 Humble + Nav2（DWB，已弃用） | 树莓派5，无 NVIDIA | 约 2000 元 |
| Waveshare HexArth | 18DOF 六足，30kg.cm 舵机 | **行进载重 1kg** | 无（仅预留接口） | 无 | 串口 + FreeRTOS 例程，可装树莓派 | 树莓派4B/5，无 NVIDIA | 千元级 |
| Waveshare WaveGo | 12DOF 四足，2.3kg.cm 舵机 | **最大负载 200–300g** | 无 | 无 | 串口 + Raspbian 例程 | 树莓派4B，无 NVIDIA | 千元级 |
| 幻尔 PuppyPi Pro | 8DOF 四足，HPS-0618SG 舵机 | 机身 900g，无载荷指标 | TOF 2D 雷达（Pro 版） | 无 | ROS1/ROS2（Pi5），SLAM 用 Gmapping/Karto（2D） | 树莓派4B/5，无 NVIDIA | ¥2999–6499 |
| **Go2 EDU Plus（对照）** | 12DOF 四足，工业级 | **8kg（极限 12kg）** | 机载 3D（L1/L2） | 官方二维码回充 | 官方 SDK + ROS2，Nav2 收录 | Orin NX 100 TOPS | 5–6 万 |

**共同缺口**：四台廉价机在"载荷、3D 雷达、回充"上无一台达标；在"IP 防护、板载 NVIDIA 算力（TensorRT/OCR）"上也无一台达标。树莓派5 轮式车虽有 ROS2 Humble + Nav2，但用的是已弃用的 DWB 局部规划器、ROS 版本非 Jazzy、2D 雷达，且是轮式（不满足四足前提）。

### 13.3 硬门槛与两条替代的澄清

**硬门槛（"有/无"，非"好/差"）**

| 门槛 | 依据 | 廉价机是否满足 |
|---|---|---|
| 载荷：背 2kg 级云台/算力 | `plan/index.md` §5（云台约 2kg/20W；Go2 载荷 8kg） | ❌（WaveGo 200–300g、HexArth 1kg、PuppyPi 机身 900g） |
| 机载 3D 雷达：Nav2 SLAM 数据源 | `plan/index.md` §3（`/utlidar/cloud`）、§9 风险 4 | ❌（无雷达，或仅 2D TOF） |
| 自动回充：P2 必须档 | `plan/index.md` §6.2、§9 风险 11 | ❌ 全无 |
| 官方 ROS2 SDK + 生态 | `plan/index.md` §3、§10-11 | ⚠️（PuppyPi 有 ROS2 但发行版未写明；其余为串口/ROS1） |
| IP 防护 | `plan/index.md` §5（进厂需现场机 A2） | ❌（Go2 本身都不满足，廉价机更甚） |
| 板载 NVIDIA 算力（TensorRT/OCR） | `plan/index.md` §3、§9 风险 8 | ❌（树莓派无 NVIDIA GPU） |

**两条替代的澄清**

1. **云台可替代（成立）**：云台作用是瞄准 + 稳像；`plan/index.md` §6.2 已写"机身相机够用则缓买"。可用固定相机（1080p/4K，几百元）+ 廉价舵机云台替代，省 3,000–4,000 元。注意省的是云台、不是相机本身——数显表 OCR 仍需清晰相机，1MP 广角玩具相机解析不出小表盘数字。
2. **3D 雷达不可"单独替代"**：本方案 §5 明确"不含外接雷达"，3D 雷达随 Go2 一体交付、无独立价签；"替代"它 = 换一台没有 3D 雷达的便宜机器人，又回到载荷/回充/二开门槛。2D 雷达（RPLIDAR 千元内）在平层慢速下"能跑"，但踩 `plan/index.md` §9 风险 2（四足晃动 → 2D 扫描面乱晃）与风险 4（金属反光 → 幻影障碍）；纯视觉 SLAM 对无算法背景团队更难、不是更省事。

### 13.4 降本杠杆（真正能省一个量级的三个决策）

| 杠杆 | 省多少 | 代价 | 状态 |
|---|---|---|---|
| 砍回充 → Go2 X | 约 2 万 | 放弃自动回充（必须档）、Orin 外挂、对外供电 | 需重开"回充=必须"定案 |
| 四足 → 工业轮式底盘 | 一个量级（万级 vs 6 万） | 放弃越障/楼梯/电缆沟，重开产品形态定案 | 需负责人拍板 |
| 仿真先行、实机延后 | 现金流后置（不省总额） | 实机联调压缩 | 计划内已有仿真先行 |

> 三者是"决策"而非"技术补丁"，均涉及推翻现有定案，需负责人明确 + 走 `/doc-edit` 同步五份文档。

### 13.5 证据表（2026-11-30 检索）

| 事实 | 等级 | 来源 | 日期 | 原文摘录或转述 | 置信度 |
|---|---|---|---|---|---|
| 树莓派5 轮式车方案：ROS2 Humble + slam_toolbox + Nav2（DWB 局部规划器）+ TensorRT YOLOv8n；RPLIDAR A1M8；约 2000 元 | 【第三方】 | CSDN 博客 https://blog.csdn.net/2601_94871597/article/details/160956123 | 2026-11-30 | 正文转述 | 低（个人博客） |
| 树莓派4B + STM32 + 安卓 APP 机器人：无 ROS，OpenCV 颜色追踪 + PID + 机械臂/夹爪 | 【第三方】 | CSDN 博客 https://blog.csdn.net/weixin_34618526/article/details/151320089 | 2026-11-30 | 正文转述 | 低（个人博客） |
| HexArth：18DOF 六足、30kg.cm 舵机、自重 2.1kg、行进载重 1kg、续航 4.5h、无激光雷达（仅预留接口）、可装树莓派 | 【官方】（微雪官网） | https://www.waveshare.net/shop/HexArth.htm | 2026-11-30 | 规格表 | 中（厂商自述） |
| WaveGo：12DOF 四足、2.3kg.cm 舵机、自重 465–554g、最大负载 200–300g、无激光雷达、7.4V 2200mAh | 【官方】（微雪官网） | https://www.waveshare.net/shop/PI4B-4GB-WAVEGO-KIT.htm | 2026-11-30 | 规格表 | 中（厂商自述） |
| PuppyPi Pro：8DOF 四足、TOF 2D 激光雷达（Pro 版）、SLAM 用 Gmapping/Karto、机身约 900g、7.4V 2200mAh、¥2999–6499 | 【第三方】 | PromptTree https://www.prompttree.cn/robot/6a682b50f110aa857361eda6 （页面自标"AI 生成，仅作参考"） | 2026-11-30 | 转述 | 低–中（待以幻尔官方为准） |

### 13.6 冲突与未确认

**已确认**

- 定案不变：Go2 EDU Plus（NX 拓展坞）、不含外接雷达、充电桩同单（2026-11-26 定案，2026-11-30 复核 + 本次对照不变）。
- 云台可缓买（`plan/index.md` §6.2 既有口径）、3D 雷达随 Go2 一体、无独立价签（`plan/index.md` §5 既有口径）。

**未确认**

1. PuppyPi Pro 的 ROS2 发行版、TOF 雷达型号与载荷指标——页面为 AI 生成，待以幻尔官方核实。
2. 四台廉价机的真实到手价（Waveshare 页面价格为 JS 渲染、本次未取到具体值；PuppyPi 为第三方口径）——待询价。
3. "砍回充 → Go2 X""四足 → 工业轮式"两个降本杠杆是否采纳——属定案变更，待负责人决定。

### 13.7 对项目的影响

- **采购**：`purchase/index.md` §2.2 推荐不变（Go2 EDU Plus）；本节不触发任何采购变更。
- **技术**：云台"可缓买"口径与 `plan/index.md` §6.2 一致，无新增技术约束。
- **决策**：13.4 三个杠杆为备选方向，未采纳前不影响任何文档；若采纳，需走 `/doc-edit` 同步五份文档。

### 13.8 建议

| 建议 | 状态 | 日期 |
|---|---|---|
| 验证机维持 Go2 EDU Plus（NX 拓展坞）、不含外接雷达、充电桩同单 | 已采纳（定案不变） | 2026-11-30 |
| 云台按"机身相机够用则缓买"执行，优先验证固定相机 + 廉价舵机云台读表 | 建议采纳（与 `plan` §6.2 一致） | 2026-11-30 |
| 三个降本杠杆（X / 轮式 / 延后实机）作为备选，提交负责人评估 | 待决策 | 2026-11-30 |
| PuppyPi Pro 等廉价机参数如需引用，先到幻尔/微雪官方核实 | 待执行 | 2026-11-30 |

### 13.9 本次新增来源

**官方（厂商官网）**

- Waveshare 微雪官网：HexArth、WaveGo 产品页。

**第三方**

- CSDN 博客两篇（2601_94871597/160956123、weixin_34618526/151320089）。
- PromptTree 机器人库 PuppyPi Pro 页（页面自标 AI 生成）。

---

## 14. As2 专项调研（2026-11-30 起，2026-12-01 二次修正）

> **用途**：核实宇树 As2 EDU 能否替代 Go2 EDU 做验证机，并厘清它在本方案里的正确定位；补充 §12.6/§12.7 的 As2 条目。
> **定案不变**：验证机仍为 Go2 EDU Plus（NX 拓展坞）、不含外接雷达、充电桩同单采购。
> **检索日期**：2026-11-30（首次）与 2026-12-01（二次修正）。宇树官方文档站（doc-cdn.unitree.com）正文直取；国内价引自高校采购公告（采购口径）。

### 14.1 结论

1. **As2 EDU 硬件比 Go2 EDU 强一档**（IP54、持续行走负载 15kg、工业级 64~128 线雷达、空载续航 4h+、极限站立 65kg），但**它更像现场机的低价竞争者，不是 Go2 验证机的替代品**。
2. **二开能力与 Go2 同源，不是排除 As2 的理由**：两者共用 unitree_sdk2 / unitree_sdk2_python / unitree_ros2，架构说明同款写"EDU 版可通过 DDS 或 ROS2 调用接口"；As2 有里程计话题 `rt/odommodestate` 与趴下指令 `StandDown()`。旧版本文档写"As2 SDK 仅 C++、无 ROS2/Python/里程计"是错的，本次已更正。
3. **真正卡住它的是三个开发阶段硬门槛**：① **雷达点云接口缺失**——官方指南无雷达接口页，DDS 常用 TOPIC 列表无点云话题（只有底层状态/里程计/IMU），Nav2 建图导航的数据源要自己逆向或找宇树确认；② **自动回充需自研**——只有接触式充电板（官方用法"遥控器操控卧倒"），无 Go2 式 `/aruco_cmd` 触发与 `/aruco_state` 反馈，对位/识别/状态反馈全要自己造；③ **超预算**——国内高校采购公告约 8.5–9.7 万，比 Go2 EDU Plus 贵约 3.5–4 万。
4. **正确定位**：不作为 P0–P2 验证机。现场机已于 2026-12-01 定为 A2 标准版（备选 B2 成套机），As2 EDU 只在 production.md §3.2 的候选对比里保留，未选。

### 14.2 关键口径（2026-12-01 官方直取）

| 项 | 口径 |
|---|---|
| 拓展坞 | Jetson Orin NX 16GB LPDDR5；稀疏 INT8 157 TOPS / 密集 78 TOPS；8 核 Cortex-A78AE 2.0GHz；出厂预装 ZED Studio、适配 ZED X 相机；默认 IP 192.168.123.164（SSH unitree/123）；**OS/JetPack 版本官方未明示** |
| 充电板 | 接触式，IP67，50.4V 7.4A 373W；官方用法"遥控器操控机器人正/反卧倒接触"，充至 95%；营销句称"可与视觉识别、SLAM 导航结合自动充电"，但**服务接口目录无回充服务页**；卧倒/起身指令（`StandDown()`/`StandUp()`）在高层运动接口里 |
| SDK | 开发套件为 unitree_sdk2（C++ 开发库），《获取SDK与开发资源》另列 unitree_sdk2_python 与 unitree_ros2；架构说明写开发接口为 DDS（C++ 及 Python）、ROS2、GST；DDS 常用 TOPIC 列表含里程计 `rt/odommodestate` 与底层状态/IMU，**无雷达点云话题**；服务接口目录无 ROS2、Python、里程计、SLAM 导航、雷达、回充的独立接口页 |
| 本体 | 持续行走负载 15kg（极限站立 65kg）、空载续航 4h+、IP54、带电池约 20kg、工业级 64~128 线雷达（点频 115.2 万/s、40m@10%、360°×189°）、最大台阶 25cm、斜坡约 40° |

### 14.3 与验证机约束对照

| 验证机约束 | Go2 EDU Plus | As2 EDU |
|---|---|---|
| 完整二开（SDK+ROS2） | ✅ SDK+ROS2，Nav2 收录，社区先例多 | ⚠️ SDK 与 Go2 同源，但无独立 ROS2/Python 接口页，Nav2 未收录，社区先例≈零 |
| 导航数据源（雷达点云） | ✅ 官方《LiDAR 服务接口》明确 `/utlidar/cloud` | ❌ 官方指南无雷达接口页、DDS 无点云话题，需逆向/询价 |
| 自动回充（必须档） | ✅ 官方二维码回充服务（程序触发） | ⚠️ 接触式充电板 + 趴下指令，回充对接需自研 |
| 预算 5–6 万 | 渠道 4.5–5 万 | ❌ 国内约 8.5–9.7 万（采购公告），超预算 |
| 零基础有可抄答案 | ✅ | ❌ 新品，社区先例≈零 |

### 14.4 证据表（2026-12-01 直取）

| 事实 | 等级 | 来源 | 日期 | 原文摘录或转述 | 置信度 |
|---|---|---|---|---|---|
| As2 四档：二次开发 Air/Pro 不支持、X/EDU 支持；充电板 X/EDU 有；Pro/X/EDU 为 IP54；X/EDU 持续行走负载 15kg、空载续航 4h+、带电池约 20kg、最大台阶 25cm、斜坡约 40°、速度 0~3.7m/s（极限约 5m/s）；EDU 高算力拓展坞"多品牌型号可选 Orin NX 等"；工业级 64~128 线雷达点频 115.2 万/s、探测 40m@10%（至多 60m）、视场 360°×189° | 【官方】 | 《关于As2》 https://support.unitree.com/home/zh/AS2_SDK_Development_Guide/about_as2 （目录显示 2026-11-30 更新） | 2026-12-01 | 规格表原文 | 高 |
| As2 EDU 拓展坞为 Jetson Orin NX 16GB：稀疏 INT8 157 TOPS / 密集 78 TOPS，8 核 A78AE 2.0GHz；出厂预装 ZED Studio；默认 IP 192.168.123.164；OS/JetPack 版本未明示 | 【官方】 | 《拓展坞使用说明》 https://support.unitree.com/home/zh/AS2_SDK_Development_Guide/about_as2_nx | 2026-12-01 | 规格表原文 | 高 |
| 充电板接触式、IP67；官方用法"遥控器操控机器人正/反卧倒接触充电"、充至 95%；"可与视觉识别、SLAM 导航结合自主规划充电路线" | 【官方】 | 《接触式充电使用说明》 https://support.unitree.com/home/zh/AS2_SDK_Development_Guide/as2_charge_pad （目录显示 2026-11-11 更新） | 2026-12-01 | 原文摘录 | 高 |
| As2 开发套件为 unitree_sdk2（C++）；《获取SDK与开发资源》另列 unitree_sdk2_python、unitree_ros2；架构说明写"EDU 版本可以通过 DDS 或 ROS2 调用接口"，开发接口为 DDS（C++ 及 Python）、ROS2、GST；DDS 常用 TOPIC 列表含里程计 `rt/odommodestate`（消息类型套用 go2/A2 模板），**无雷达点云话题** | 【官方】 | 《获取SDK与开发资源》 https://support.unitree.com/home/zh/AS2_SDK_Development_Guide/get_sdk （目录显示 2026-12-01 更新）、《SDK概述》《软件架构说明》《DDS通信接口》及开发指南目录 | 2026-12-01 | 原文摘录与目录 | 高（"无点云话题/接口页"以 2026-12-01 目录为准） |
| As2 高层运动接口含 `StandDown()`（趴下）、`StandUp()`（站高）、`RecoveryStand()`（恢复站立）、`Sit()`（坐姿）、`Move()`（速度） | 【官方】 | 《高层运动服务接口》 https://support.unitree.com/home/zh/AS2_SDK_Development_Guide/sport_client_interface | 2026-12-01 | 原文摘录 | 高 |
| As2 EDU 国内高校采购公告口径（2026-09～11）：深圳大学 As2 Edu 旗舰版 ¥85,499、As2-W Edu 旗舰版 ¥92,499；中山大学 As2-W Edu 激光智能版中标 ¥85,900；中南大学 As2 Edu 旗舰版-A（含 R1-7a 机械臂）成交 ¥97,800；武汉大学/同济大学 As2-W Edu 激光智能版预算 ¥86,999 | 【采购公告】 | 深圳大学竞价结果 https://www.qianlima.com/bid-621253640.html ；中山大学中标通知 https://m.yfbzb.com/winbid/detail/20261008_636322831.html ；中南大学结果公告 https://hunan.jianyu360.cn/jybx/20261110_261109102200900.html ；武汉大学分散采购备案 https://zb.whu.edu.cn/info/1027/143101.htm | 2026-12-01 | 采购公告/中标价 | 中（采购口径，非官方裸机报价，待宇树询价） |

### 14.5 待确认

1. As2 EDU **国内官方裸机价**——高校采购公告约 8.5–9.7 万（多为 As2-W 轮足或含机械臂/深度相机×3 的高配，裸四足 + 100 TOPS 拓展坞价待向宇树询价）。
2. As2 拓展坞 **OS/JetPack 版本**——官方文档未明示，待向宇树确认（决定能否跑 Jazzy）。
3. As2 **雷达点云话题名**——官方指南 DDS 常用 TOPIC 列表无点云话题，待向宇树确认（是否类似 A2 的 `rt/unitree/slam_lidar/points`，或走 unilidar_sdk2 的 `/unilidar/cloud`）。
4. 充电板是否藏程序触发接口——目录无回充页，营销句指向"用户自集成"，待向宇树确认边界。

### 14.6 对项目的影响与建议

- **验证机**：维持 Go2 EDU Plus（定案不变）；As2 EDU 不作验证机。核验结论：二开能力两者同源，As2 不满足的是雷达点云接口（导航数据源）、自动回充（必须档）与预算三条硬门槛。
- **P3 现场机**：2026-12-01 用户定为 A2 标准版（备选 B2 成套机）；As2 EDU 未选，详见 `research/hardware/production.md` §3.2。
- **对 §12.8 未确认第 2 条**：As2"回充能否由程序触发"现可判断为——官方无现成回充服务、卧倒/起身指令可下发但对接需自研，而非仅"待确认"。
