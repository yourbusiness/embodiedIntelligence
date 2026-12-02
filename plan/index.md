# 工厂巡检四足机器狗 · 技术研发方案

> **版本**：v1.18（2026-12-01 十八次修订——按用户定案把现场机由 B2 成套机改为宇树 A2 标准版，B2 成套机改为备选；防护由硬指标改为软指标；联动 §4/§5/§6.2/§9-12/§10-6/§10-12/§10-19/§11，同步 `plan/index_v2.md`、`purchase/index.md`、`research/hardware/` 与项目配置；同日文件夹去掉数字前缀，周报与问答文件夹删除；详见文末版本记录）；v1.17（2026-11-29 十七次修订——§7 分工对照注记明确 `plan/prompt.md` 为只读原始需求，删除“下轮修订 prompt.md”的建议；不改变团队分工或技术结论；同步 `2_report`、`3_question` 与项目配置；详见文末版本记录）；v1.16（2026-11-27 十六次修订——按用户定案同步三人均衡分工与统一称谓：研发 3 人记为研发 A、研发 B、研发 C，不区分前后端；"数字表读数"定为数显表 OCR（必须档），指针表读数列为争取档；联动 §1/§3/§6.2/§7/§8/§9/§10-18，同步 `2_report`、`3_question`、`4_purchase`、`5_research` 与项目配置；详见文末版本记录）；v1.15（2026-11-27 十五次修订——感知集成改由后端 A 主责，前端不再承担：联动 §7/§8.1/§8.2/§8.4，同步 `3_question`、`5_research`；详见文末版本记录）；v1.14（2026-11-27 十四次修订——团队口径改为 5 人：研发 3 人（2 后端 + 1 前端）+ 1 产品 + 1 负责人，不设专职测试，测试由研发自测、产品把关验收；自动回充确认为 P2 退出标准（必须档）；联动 §1/§5/§6.2/§7/§10-18，同步 `2_report`、`3_question`、`4_purchase`、`5_research` 与项目配置；详见文末版本记录）；v1.13（2026-11-26 十三次修订——云台从 P0 采购清单移到 P2：本期只买可见光云台（T+2 询价、T+3 下单、T+4 前到货），双光留二期；开发配套改为新购笔记本 ×3；外挂算力去掉 IP54+ 要求；联动 §4/§5/§6.2/§10-6，同步 `2_report`、`3_question`、`4_purchase`；详见文末版本记录）；v1.12（2026-11-26 十二次修订——研发阶段统一为三阶段：MVP 阶段（P0+P1）、功能集成（P2）、量产机改造（P3），P4 超出本期；删除全部外部顾问表述与 2–5 万元顾问预算，C++ 插件级定制、2.5D 可通行性不在本期范围；联动 §1/§5/§6.2/§7/§8/§9，同步 `2_report`、`3_question`、`4_purchase`；详见文末版本记录）；v1.11（2026-11-26 十一次修订——团队口径按 6 人定案：不设专职 C++，C++ 深度定制改由外部顾问承接；联动 §1/§5/§6.2/§7/§8/§9-10/§10-18，并同步 `3_question`；详见文末版本记录）；v1.10（2026-11-26 十次修订——回充与外接雷达口径按宇树官方文档正文更正：验证机定为 Go2 EDU Plus 不含外接雷达、NX 拓展坞；自动回充改为"Nav2 回桩＋官方二维码回充服务对接"，充电桩随验证机采购；联动 §3/§5/§6.2/§9-11/§10-5/§10-19，新增 §10-20。详见文末版本记录）；v1.9（2026-11-24 九次修订——按复核意见修正：Go2 价格口径与官网快照不一致、雷达型号年口径、自动回充 SKU 前置条件、PRO 载荷极限、Nav2 CVE 区间、华经数据窗、foxglove 版本、P0 交期与 P1 分层验收、分工确认等；详见文末版本记录）；v1.8（2026-11-24 八次修订——外部独立核查后的修订：Go2 价格按 2026-06 降价更新、咸亨/国网成本口径拆分、EDU 拓展坞改为随 SKU 交付、新增外挂 x86 算力采购科目、Nav2/PaddleOCR/robot_odom 细节修正、交界项时序收紧。详见文末版本记录）；v1.7（2026-11-24 七次修订——机载算力与 ROS 发行版专项核验：Go2 EDU 出厂 JetPack 5.1.1/Ubuntu 20.04，不能运行 Jazzy；新增 §3 算力约束、§4 算力部署层、§9 风险 13、§10-19，联动 §5/§6/§8；并修正 quadruped_ros2_control 的 Isaac Sim 状态、robot_localization 版本号、RF-DETR 许可证细节、Humble→Fortress 配套。详见文末版本记录）；v1.6（2026-11-24 六次修订——按本人确认重构 §8 个人路线为"Python（ROS2/Nav2）切入的机器人软件主线 + Web 仅兼顾调试面板"，联动 §7/§9/§10；v1.5 同日五次修订调整 §8 定位并同步 `plan/prompt.md` 笔误；v1.4 同日四次网络复核，v1.3 同日三次复核，v1.2/v1.1 为 2026-11-23 复核，v1.0 同日定稿）
> **产出方式**：4 路独立并行调研（本体生态 / 软件技术栈 / 巡检业务与平台 / 个人学习路径）+ 关键选型级事实一手核验（endoflife.date、unitree_ros2 README、宇树官网/手册、Nav2 官方文档）。关键结论标注来源；未闭环项标注"待询价/待验证"。
> **输入**：见 `plan/prompt.md` 背景段（公司背景、团队构成、任务要求）。

---

## 1. 背景摘要

- 公司为第三方软件研发公司（企业级管理系统），新开具身智能产品方向：工厂厂房内自动巡检的四足机器狗。
- 团队：研发 3 人（记为研发 A、研发 B、研发 C，不区分前后端）+ 1 产品 + 1 负责人（领导），共 5 人；不设专职测试（测试由研发自测、产品把关验收），不设专职 C++/算法，本期不做插件级 C++ 定制与 2.5D 可通行性；无机器人/硬件/算法背景。
- 分工（2026-11-27 按三人均衡确定，见 §7）：研发 A 管机载集成（采购装机、速度链路与安全机制、传感器接入，T+3 后接感知与回充）；研发 B 管平台与工具链（CI 与回归流水线、机器人-平台接口与机器人侧接入客户端、巡检平台）；研发 C 管导航（环境、仿真、Nav2、巡检编排、边缘自治）。本人为研发 C。

## 2. 总体判断（方案地基，5 条）

1. **产品形态：采购成品四足狗 + 二次开发**。公司无机械/电控/算法储备，自研本体不可行也不必要。成本口径须分开引用（2026-11-24 复核）：**国网《2026 年具身智能发展规划》口径**（界面新闻 2026-04-24 独家引内部文件）——一名电网巡检员年均成本约 30 万元、一台机器狗采购价约 **50 万–100 万元**，国网测算单设备年省人工 50 万–80 万元、**投资回收期 2–3 年**；**咸亨国际口径**（界面新闻 2026-05-19 专访）——2026 年机器狗销售目标 100 台、**平均单价 90 万–100 万元**（电网巡检配置）。故"约 3 年多人工成本"仅在取 100 万上限、按 30 万/年单人成本推算时成立，取 50 万下限约 1.7 年——**对外报价与商业论证应统一按"50 万–100 万区间 + 具体配置"表述**，不可只取 100 万（高估回收期）或只取 50 万（低估合同额）；**另需注意：同一报道同时给出"单设备年省人工 50 万–80 万元、投资回收期 2–3 年"，与 30 万/人/年、50–100 万/台的假设并不完全自洽（按年省 50–80 万推算回收期约 0.6–2 年；按单人 30 万推算约 1.7–3.3 年），原文未说明是否含运维/软件/部署成本——对外引用应注明口径与假设，不宜用单一回收期做承诺**；行业定制报价拆解显示本体约占合同额 40%-50%，其余为感知/算力/防护/集成/交付——**软件、平台与业务集成是差异化与利润的主要空间**（该拆分非厂商官方报价，属行业口径推断，需在项目报价中验证；见 §11 来源）。
2. **四足，不做二足/人形**。`plan/prompt.md` 背景中"四足或二足"收敛为四足：人形 2026 年仍处展示/科研教育期（宇树 2025 **全年营收**口径：人形 51.78%、四足 41.62%；**下游应用结构为招股书 2025 年 1-9 月口径**：人形中约 91% 来自科研教育+商业消费、行业应用约 9%，四足约 74% 来自科研教育+消费（31.58%+42.30%≈73.88%）；数字以招股书/浦银国际研报为准——36氪转述文正文仅定性、数字在图表，其"全年营收 17.08 亿"与招股书 16.99 亿不一致），可靠性/续航/成本尚不满足巡检主力要求。轮式是平整地面低成本竞品，四足的不可替代价值在**楼梯、台阶、电缆沟、越障**——选择客户场景时主动利用。但本方案 P1-P3 的导航栈以 2D Nav2 + 平层为主，本期导航栈按平层交付，2.5D 可通行性不做；若目标客户确实要求楼梯/越障，在 P0 场景筛查时明确列为二期范围，避免"卖点越障、交付平层"的错位。
3. **公司初拟技术栈判定**：ROS2 ✅（选 Jazzy）；Nav2 ✅；Gazebo Harmonic ✅；"ROS DDS" ⚠️ 概念修正为 rmw 选型（DDS 是 ROS2 内置中间件层，非独立技术项）；**MuJoCo ❌ 删除**（定位是步态 RL/MPC 研究/仿真引擎，本项目运动控制由狗出厂固件封闭完成；个别四足控制项目同时支持 MuJoCo，属 sim2real/研究用途，本项目不作为主栈）。
4. **差异化定位**：导航用开源 Nav2 集成（不自研算法），公司兵力集中在**巡检业务平台 + 与客户 MES/DCS/工单系统的业务闭环 + 轻量 Web 数字孪生**——现有机器人厂商的普遍短板、软件公司的主场（多家厂商官网对标确认）。
5. **切入场景**：一般制造业厂房/园区优先。电力市场已被国网系+双雄占据（变电站巡检机器人按中标包数 CR4≈48.8%——朗驰欣创 13.4%+亿嘉和 13.4%+浙江国自 12.2%+鲁能智能 9.8%，出自华经产业研究院，**该文图表明确标注"时间范围为 2018–2020 年合计"，并非 2021 年基期、也不是"未标注统计窗"；同文另有按中标金额口径 CR4≈58.2%（朗驰欣创 16.3%、鲁能智能 16.3%、浙江国自 16.1%、亿嘉和 9.5%），引用须坚持按包数口径**；另有头豹称 CR4>50%，口径不一）；化工是高价值场景但防爆是硬门槛（Ex IIC/IIB 认证），作为二期方向。

## 3. 技术栈选型（修正后完整版）

| 层 | 选型 | 版本/依据 |
|---|---|---|
| 操作系统 | 开发机/外挂算力：**Ubuntu 24.04 LTS**；**Go2 板载 Orin：出厂 JetPack 5.1.1 / Ubuntu 20.04，不作为 Jazzy 运行环境**（以交付机实测为准，见 §10-19） | Jazzy 官方二进制仅 24.04（22.04 需源码编或容器）；Go2 EDU 出厂 JP5.1.1（TRT 8.5）；社区可刷 JP6.2.2（22.04）/JP7.2（24.04），均非 Unitree 官方支持 |
| 机器人框架 | **ROS 2 Jazzy Jalisco**（LTS→2029-05-31） | Humble 2027-05 停服、Kilted 2026-12 停服、Lyrical Luth（LTS→2031-05）生态未跟上；Jazzy 发布 2.5 年处成熟期（endoflife.date 一手核验）。**产品生命周期长于 Jazzy：设 2027 Q2 评估 Lyrical 迁移（见 §10-10）** |
| 中间件 | 默认 Fast DDS；**机器人侧进程切 rmw_cyclonedds_cpp**（CYCLONEDDS_URI 绑定网卡、开发机手动 192.168.123.99/24；Domain 0 为 ROS 2 默认值，README 并未涉及） | 宇树官方 README（一手核验；2026-11-24 复核确认：宇树侧 CycloneDDS 0.10.2、CYCLONEDDS_URI 绑定网卡、192.168.123.99/24——README 全文无 ROS_DOMAIN_ID/Domain 0 表述）；传感器话题 QoS 用 best_effort（社区实践口径，如 go2_ros2_sdk）；Zenoh 为弱网备选（Jazzy 有 ros-jazzy-rmw-zenoh-cpp 二进制，但非 Tier-1、无稳定性承诺且有 wire-breaking 回移，生产慎用）。**注意：RMW 是进程级选择，不是"链路级"；若平台/前端进程用 Fast DDS，与狗通信需 domain bridge 或统一 RMW（见 §10-11）** |
| 导航 | **Nav2 1.3.x**：Smac Planner + RPP/MPPI 控制器（MPPI 官方口径支持足式机器人：ROSCon 2023 演讲与官方插件选型表；但 motion_model 参数仅 DiffDrive/Omni/Ackermann 三个取值、无 Legged，足式实际按 DiffDrive 配置）+ 行为树（Groot2 编辑，运行时加载免编译） | Jazzy 上仍维护（**1.3.14，2026-10-17；1.3.12 为 2026-04-29；1.3.13 为 Jazzy sync（2026 年中）**，P0 装机取当时最新补丁版；**CVE-2026-26011 影响 ≤1.3.11，1.3.12+ 已修复**）；Go2/G1 在 Nav2 官方 Robots Using 列表（已确认，见 §11） |
| SLAM/定位 | **slam_toolbox**（建图 + localization 模式）+ AMCL 备选；3D 增强备选 Point-LIO/FAST-LIO（**机载雷达可直接跑，有官方+社区先例**：宇树 L2 官网页提供"仅 L2+内置 IMU 跑 POINT-LIO"开源方案、CMU 栈仅用机载 L1+IMU；外接 Livox Mid-360 为精度/量程/稳定性增强项，非必需，若需再另列采购；**宇树拓展坞上的 SLAM 导航服务只认官方购入的 Mid-360/XT16，官方写明面向教育科研、限静态室内 25m×25m，本期不采用，回充也不依赖它**） | cartographer 上游已停止维护（README 明示无新开发），排除 |
| 速度链路 | Nav2 `/cmd_vel` → **twist_mux**（遥控>导航仲裁）→ sport 桥接节点（把速度指令转为发布到宇树话题 `/api/sport/request` 的 unitree_api::msg::Request，各开源项目命名不一，如 go2_ros2_sdk 的 driver 节点；**可 Python 原型先行：rclpy/unitree_sdk2_python，C++ 化为性能优化项**）→ 狗自带运动控制器 | Go2 开源全栈项目验证的通行架构（unitree_ros2 README 与官方 ROS2_service 文档） |
| 里程计 | 狗自带 `/utlidar/robot_odom`（首选，时戳对齐好；该话题出自里程计服务、官方 LiDAR_service 页未列，固件/型号间可用性有波动；**该话题发布者为 `_CREATED_BY_BARE_DDS_APP_`，不是标准 ROS 2 节点——在 domain bridge/非 0 域下常见"可见但 0 消息"，部分机型需在厂商 Web 控制台激活对应模块后才出数（社区实测约 150 Hz），为 P1 排障首要检查项**）；EKF 融合为可选项（robot_localization **仍在维护**——2026-03 已合并 EKF/UKF lifecycle 支持（#959）；具体版本号以官方 CHANGELOG 实时为准，本方案不锁定） | 社区项目实测结论 + 官方 CHANGELOG（jazzy-devel/master 分支）；**P0/P1 需在实机确认 X/EDU 均发布该话题** |
| 仿真 | **Gazebo Harmonic + ros_gz**（jazzy 分支官方二进制配套；支持期 Sep 2023–May 2029，与 Jazzy 同寿；若启用 Humble 兜底，官方配套为 Gazebo Fortress，Harmonic 需源码编 ros_gz） | ros_gz 官方兼容矩阵；Ionic 2026-12 EOL 勿选 |
| 边缘 AI | 检测/OCR/表盘读数（数字表读数指数显表，走 OCR，列必须档；指针表读数走"检测→透视校正→指针角度→量程换算"，列争取档——2026-11-27 定）+ TensorRT on Jetson Orin（FP16 起步，精度敏感模型慎用 INT8；**TensorRT 版本以交付机 JetPack 为准：Go2 EDU 出厂 JP5.1.1→8.5、JP6.2→10.3、JP7.2→10.16**）；**VLM 只用于低置信度复核/告警解释/报告生成，不用于精读数**。**检测模型许可二选一：Ultralytics Enterprise License（YOLOv8/11/26 为 AGPL-3.0）或 Apache-2.0 替代（D-FINE/RT-DETRv2/YOLOX 全量 Apache-2.0；RF-DETR 仅 Nano/S/M/L 为 Apache-2.0、其余尺寸为 PML 1.0；RT-DETRv2 无独立仓库、在 lyuwenyu/RT-DETR 主仓库）；OCR 用 PaddleOCR 3.x（Apache-2.0；2.x 的版面分析/文档处理链路依赖 PyMuPDF、pdf2docx（AGPL-3.0），3.x 已移除——须锁 3.x）** | VLM 精读不可靠（DialBench 论文 RPM-10K 基准：MRLM（论文自述 8.7B，参数未独立核到）量程归一化误差≤1% 准确率 62.4%、角度 Rel<0.05 下 70.9%；arXiv v1 未经同行评审，见 §10-8）；宇树官方方案同为"几何法读数+VLM 解释"混合式。**AGPL 商用闭源交付需企业许可，见 §9 风险 9** |
| Web/可视化 | rosbridge + roslibjs（控制类）+ **foxglove_bridge**（高频 TF/点云，性能显著优于 rosbridge；**ROS 2 版已迁至 foxglove/foxglove-sdk、旧仓仅剩 ROS 1 维护——Jazzy 包 3.4.x（当前 3.4.3，2026-07）在发，P0 装机复验，见 §10-17**）+ Three.js/urdf-loader（数字孪生）+ WebRTC（远程视频，亚秒级）+ RVizWeb/Vizanti（地面站备选） | 全链路 2026 成熟；Foxglove Studio 最后开源版为 2024-02 的 v1.87.0、其后 2.x 闭源；免费层 3 开发者席位/10GB 云存储/5 设备/1 项目（永久免费），仅作调试工具，面向客户的可视化走自研 Web |
| 平台后端 | 公司现有企业级技术栈 + 时序库（TDengine/InfluxDB，读数趋势）+ 对象存储（图片/视频取证） | 复用公司能力 |
| 交付 | Docker 容器化：**平台端与外挂 x86 全量**；**Orin 侧仅 TensorRT 推理服务容器（需 nvidia runtime）**——JP5.1.1/Ubuntu 20.04 上不建议跑 Jazzy 容器（官方不支持，且 GPU/TensorRT/CUDA 与 L4T 35 栈不匹配；CPU-only 容器理论可行但无工程意义）；拓展坞 Orin 另跑厂商预编译的二维码回充服务（见 §10-20） | 参考项目全 Docker 化 + §10-19 算力拓扑 |
| **明确不做** | MuJoCo、自研步态/RL、人形本体、自研 SLAM 算法 | — |

## 4. 系统架构（七层）

```
云平台层    巡检平台（Web）：地图/点位管理、任务调度（例行/专项/定时/遥控接管）、
           告警-缺陷-工单闭环、报表趋势、3D 可视化、视频监控、
           MES/DCS/工单系统对接、多机调度
通信层      WiFi6 厂区漫游 / 5G（跨建筑）；遥控视频 WebRTC，
           存量安防对接 RTSP/GB28181；断网时边缘自治
边缘自治层  导航（Nav2 + slam_toolbox 定位）、AI 推理（检测模型 + 表盘解算）、
           巡检任务执行引擎、rosbag2 记录、看门狗
算力部署层  外挂 x86 计算机（Ubuntu 24.04 + Jazzy：Nav2/SLAM/感知集成）/
           狗载 Orin（JetPack 5.1.1：TensorRT 推理服务；拓展坞 Orin 另跑厂商二维码回充服务）/ 地面站；见 §10-19
集成接入层  厂商中立机器人抽象接口（速度/里程计/点云/电池/充电事件），
           先适配宇树，预留云深处等
机器人本体  宇树 Go2 EDU Plus（验证机）/ A2 标准版（现场机主力；B2 成套机备选）+ 可见光云台（本期；双光二期）+ 自动充电桩
运维层      OTA、远程诊断、日志、Foxglove/自研 Web 面板
```

> 通信/集成层待细化：WiFi6 漫游需 802.11r/k/v 与厂区 AP 勘测；MES/DCS 对接明确 OPC UA/Modbus TCP/Profinet；OT/IT 隔离、等保与视频数据合规在 P2 前出方案。

## 5. 硬件选型与预算量级

| 用途 | 型号 | 价格量级 | 说明 |
|---|---|---|---|
| **验证机（P0 采购；档位已定，价格与配置待书面确认）** | 宇树 **Go2 EDU Plus（推荐，不含外接雷达，NX 拓展坞）**；Go2 X 仅在接口书面确认后可考虑 | **2026-06 媒体报道/淘宝客服口径：AIR ¥8,997（原 ¥9,997）、PRO ¥15,600（原 ¥18,600）；但宇树中文官网现页仍为 AIR ¥9,997 起、PRO ¥18,600、X ¥29,999，EDU"联系销售"（2026-11-24 快照）**；X ¥29,999（降价报道未涉及 X，以官网/询价为准）；EDU 官网"联系销售"，渠道价智能版 **¥44,999～49,999**（2026 年降价后公开渠道出现 ¥44,999，待书面询价确认）、激光智能版 **¥69,999～79,999**（ZOL 2026-03 挂 ¥69,999、太平洋产品库 ¥79,999；同济 2026-09 采购预算 ¥70,000 含 Mid-360+深度相机）；EDU 系列 2026 年中亦有下调（国际渠道约 -$1,800~2,800）——**以上为 2026-11-24 检索，下单前以官方/渠道实时核价** | **绝不能买 AIR/PRO 做开发（无官方二开权限）**。X：8 核 CPU + 8000mAh（约 1-2h）、**无 Orin、无深度相机、无足端力传感器**，官方二开标记为"◕"半支持（RobotShop 记作 Partial）；**拓展坞/供电/网口口径（官网规格表 X 列"高算力模组 ○"即不配拓展坞；拓展坞为 EDU 级（市场按 SKU 随整机交付，官方手册写作"可选配"），含双千兆 RJ45、可载 Orin Nano 40 TOPS/Orin NX 100 TOPS 模块；12V/3A 与 5V/3A 对外供电为**拓展坞的输出**（官方《附加设备》接口表：1 路 12V/3A、1 路 5V/3A "输出对外用户拓展"），拓展坞自身为 16-60V DC 输入；注意 RobotShop X 页混入 EDU 参数、不可靠不作依据；但其标注的"Charging Pile Compatibility: Yes"与宇树官网规格表 X 列 ● 一致——X 可手动放桩充电，自动回充做不到（二维码回充服务要求 NX 拓展坞，X 无拓展坞；SLAM 导航服务要求拓展坞＋官方外接雷达））**。EDU：15000mAh（约 2-4h）、Orin 模组（Nano/NX 二选一，所在载板/拓展坞形态以 SKU 配置单为准）、足端力与深度相机官网标配（深度相机列 ●；官方《关于 Go2》写明型号为 D435i（配置表列 ●；经销商手册标 Optional）——以配置单为准）、拓展坞随 SKU 交付（EDU Standard=Orin Nano 8GB/40 TOPS、EDU Plus=Orin NX 16GB/100 TOPS；官方手册表述为"可选配"，下单以配置单为准）、完整 SDK。**注意：P2 自动回充的前提是 NX 拓展坞＋充电桩，不是外接雷达**——回桩用我们自己的 Nav2（机身雷达点云），趴上充电板由官方"二维码回充服务"完成（仅用前置相机，跑在 NX 拓展坞上，往 `/aruco_cmd` 发 `aruco_start` 触发）。P0 采购须把"EDU Plus（NX 拓展坞）+ 充电桩 + 快充"写入配置单，并注明拓展坞为 NX 版、随机固件支持二维码回充服务；外接雷达本期不买（宇树 SLAM 导航服务必须配官方购入的 Mid-360/XT16，且官方写明仅面向教育科研、限静态室内 25m×25m、连续使用不超过 30 分钟，我们不采用该导航，详见 `research/hardware/charge.md`）。若不要求 P2 自动回充，EDU 智能版与 X 差价约 1.5-2 万（按 EDU 44,999–49,999 与 X 29,999 计）；**若要求 P2 自动回充，只需 EDU Plus＋充电桩，不必升激光智能版**——比激光智能版省约 1-3 万（雷达与宇树的导航软件服务，按 Plus 5-6 万估）；与 X 的差价按 Plus＋桩计约 3-4 万。预算按不含外接雷达的 EDU Plus 计。**建议直接 EDU，避免 P2"上 Orin"与云台集成返工**；若坚持 X，须书面确认拓展坞/供电/网口/LiDAR 与 odom 话题/sport API/充电桩协议（见 §10-5） |
| **外挂算力（v1.8 新增；与验证机同期采购）** | x86 迷你工作站/工控机（Ubuntu 24.04 + ROS 2 Jazzy：Nav2/SLAM/感知集成） | 约 4,500–5,500 元（**询价**，详见 `purchase/index.md` §2.3；选型推导见 `research/hardware/computing_platform.md`） | §4/§10-19 算力拓扑的唯一 Jazzy 运行环境——v1.7 引入"外挂 x86 + Orin 仅 TensorRT 服务"后，该机是机器人端软件的实际载体，此前未进预算与采购清单。建议规格：≥8 核、≥32GB 内存、≥1TB SSD、双千兆网口（一路独立接狗 192.168.123.0/24）、12V/24V 宽压或独立电池；装狗背需减振（Go2 仅用于办公区研发与演示，不做防护等级要求）。**与验证机同期下单**，否则 P1 无 Jazzy 运行环境 |
| **现场机（主力，P3；2026-12-01 定案）** | 宇树 **A2 标准版**（约 42kg、IP56、-20~55℃、JT128 激光雷达 ×1 + 高清相机 ×1、标配 8 核 CPU + Intel Core i7 用户开发单元（出厂 Ubuntu 22.04，官方写明可部署用户程序）、A2 专用智能自主充电桩为选配；最大台阶 30 cm、最大攀爬约 0.5–1 m；空载 5 h 以上）。**备选：B2 成套机**（IP67，约 60kg，持续行走负载 >40 kg；仅在现场要求整机 IP67 或 A2 验证不通过时启用） | **A2 整机以询价为准**：经销商参考价 ¥129,900（2026-04-17 中关村在线，单一渠道）；海外经销商挂牌 €31,200 含税起（€26,000 不含税，2026-12-01）；A2 智能自主充电桩、接触式充电板、现场云台相机询价。**备选 B2 以询价为准**：海外经销商 €58,800 含税起（€49,000 不含税）；官方海外商店挂 $100,000（占位，需联系销售）；国内渠道价未获官方核实（第三方聚合站给出 CNY 40 万–68 万区间，"43 万起"仍无一手来源）；成套（含载荷平台）60-100 万为行业口径，非厂商报价（2026-11-26 定 B2 时的估算）。选型依据见 `research/hardware/production.md` | 防护为软指标（工厂室内、环境可控，2026-12-01 定案）；云深处 X30 等行业机经评估不选（理由见 `research/hardware/production.md` §3.2） |
| 载荷起步 | **可见光云台（本期，P2 采购：T+2 询价、T+3 下单、T+4 前到货）**；可见光+热成像双光云台留二期 | 可见光云台单件零售约 3,600–4,100 元（海外平台折算，国内**询价**）；双光工业级数万元级（**询价**） | 声学成像（约 10 万级）/气体检测（数万）按客户场景后配；载荷成本排序：声学>热成像>气体>音频。**Go2 载荷：AIR ≈7kg（极限 10kg）、PRO ≈8kg（极限 10kg）、X/EDU ≈8kg（极限 12kg）——官网规格表口径**，公开云台集成案例为 EDU（双光谱云台约 2kg/20W，经拓展坞 12V 供电 + 网口 RTSP；案例参数待厂商确认）；X 若不能用拓展坞，需外挂支架+独立供电，风险高 |
| 充电桩 | 随整机选配 | 未公开，**询价**（海外挂牌 1,080 欧元含税） | 两家均为选配件单独计价，采购清单必须写入并含对接调试；**Go2 桩随验证机同期下单**——P1 才下单则 4-6 周交期（渠道经验值，待询价确认）后仅剩约 2-4 周联调，而 P1 退出标准已要求"返回充电点"；现场机（A2）的充电桩随整机同期采购；**X 官方规格表充电桩支持为 ●（可手动放桩充电）；EDU 的自动回充要求 NX 拓展坞＋充电桩（二维码回充服务），不需要外接雷达；外接雷达与 SLAM 导航服务本期不采购** |

- 化工防爆（二期方向）：宇树 B2 防爆版 / 七腾防爆四足需专项确认——七腾与巴斯夫已签合作备忘录（2026-04-02，巴斯夫官方新闻稿）；"IIB T4 Gb"防爆等级原引中新网重庆 2024-04，**2026-11-24 复核未检索到直接来源，降级为"待厂商确认"**，证书原件必须索取；防爆是整机+载荷+充电桩的系统认证，需按区域分级（Zone 1/2）另行评估。
- 市场锚点：国网 2026 集采四足巡检狗 5000 台、预算 15 亿（约 30 万/台，为设备采购均价；**源自界面新闻对国网内部文件的独家报道（2026-04-24），财联社等为同稿转载——系单一信息源**，非国网官方公告）——四足巡检已从试点进入批量集采阶段。**注意同一份国网报道同时出现"单机采购价 50 万–100 万"与"集采均价 30 万/台"两个口径（可能分别对应单机价与批量集采价）；咸亨 90 万–100 万是 2026 年含巡检配置的销售均价——三者不可直接对比，报价时应统一按"本体/载荷/平台/集成/交付"拆项**。
- 防护与环境：宇树官方用户手册/安全说明明确写 **Go2 不防水、不防尘**（第三方 IP54 非官方口径）；P3 现场机为 **A2 标准版（IP56）**：防护是软指标（2026-12-01 用户定案，工厂室内、环境可控），不再要求整机 IP67；现场要求 IP67 时改用备选 B2 成套机。Go2 仅用于办公区/演示/研发，不进工厂现场。
- 开发配套：每名开发人员 **32GB 内存**（16GB 为下限，Gazebo+Nav2+RViz 偏紧）；开发机为新购笔记本 ×3（原厂 32GB / 1TB / RTX 独显，约 8,800 元/台），旧机升级为保底方案（`purchase/index.md` §2.1）；厂房 WiFi6 覆盖（P3 前部署，优先用客户厂区现有网络，见 `purchase/index.md` §4.1）。
- 预算框架（P0 定案，以下为科目而非报价）：验证机+载荷+充电桩+**外挂算力（x86）**；现场机 A2+充电桩+现场云台（备选 B2 成套）；开发工作站/网络；数据标注；现场实施/差旅；5 人 12 个月人力。P0 输出"科目×P0-P3×金额/询价状态"总表，避免只盯单机价格。
- 采购合同必须写入：二开范围/SDK 与固件版本、话题与接口清单、充电桩协议、备件/维保、保修条款（尤其 Go2 不防水不防尘）、到货验收项。

## 6. 研发流程与里程碑（T = 立项启动日）

### 6.1 研发流程（工程实践，P0 定稿）

- **迭代节奏**：2 周一个迭代；P0–P4 每阶段末做阶段门评审（demo + 指标 + 风险复盘）。
- **需求与设计**：产品维护需求池/PRD；跨模块接口（话题/服务/消息、平台 API）先出 ADR/接口文档再开发；机器人端参数与行为树 XML 纳入版本管理。
- **代码管理**：ROS 2 workspace（`src/` 下按包）统一仓库；功能分支 + PR（至少 1 人评审），禁止直接推主干。
- **CI**：`colcon build/test` + `ament_lint` + 单元测试；headless Gazebo 仿真回归 + rosbag 回放回归；机器人端/平台端镜像构建。
- **发布与版本**：语义化版本 + changelog；机器人端镜像/参数包打 tag；现场升级走 OTA 灰度，保留回滚镜像。
- **文档**：环境搭建/部署/调参/现场排障 runbook；现场问题回写 wiki；ADR 记录关键选型（RMW、仿真、检测模型许可等）。
- **缺陷与验收**：缺陷分级（阻塞/严重/一般）；每阶段 Definition of Done = 代码合并 + 测试通过 + 文档更新 + demo 可复现。
- **周会/看板**：每周同步进度/风险/依赖；采购、招聘、客户现场列为独立跟踪项。

### 6.2 里程碑

项目按三个研发阶段推进（P0–P4 为里程碑编号）：**MVP 阶段 = P0 预研定案 + P1 原型打通**（跑通仿真与验证机，团队入门机器人开发）；**功能集成 = P2 MVP**（在验证机上按客户需求加业务功能：拍照、识别、巡检、避障、回充）；**量产机改造 = P3 试点部署**（前半段公司内改造与测试量产机，后半段进厂实地调试至达标）；P4 产品化超出本期范围。P2 功能跑通在 T+6，T+6~T+8 为稳定验收缓冲，T+8 为验证机 MVP 验收点；量产机改造自 T+8 验收后下单；A2 交期未查到（原按 B2 估 8-12 周），公司内改造测试后进厂，整体暂按 T+14~T+17，待交期确认后复核。

| 阶段 | 周期 | 退出标准（验收口径） | 关键活动 |
|---|---|---|---|
| **P0 预研定案**（MVP 阶段） | T ~ T+1月（采购交期 4-6 周；未到货则 P0 顺延至到货，P1 后移） | 验证机到货（若延期，以"下单完成 + 到货计划书面确认"为 P0 出口，P1 顺延）；全队开发环境就绪；本方案定稿宣贯；**X/EDU 档位、拓展坞/供电/话题/充电桩书面确认完成；交付机 JetPack/TensorRT 版本、Orin 型号（Nano/NX）、拓展坞网口实测确认；检测模型许可策略与预算总表定案** | 采购 Go2 EDU Plus（**不含外接雷达，确认含 Orin NX 16GB/100 TOPS 的 NX 拓展坞**——P2 推理与二维码回充服务依赖该拓展坞；或经书面确认的 X）+ 充电桩（**采购留 4-6 周交期缓冲，到货延期则 P1 相应顺延**）+ **外挂 x86 算力机（§5 新增行，与验证机同期下单）**；WSL2/双系统环境；宇树/云深处商务接触拿实价与二开范围书面确认；**P0 验收含：`/utlidar/cloud`、`/utlidar/robot_odom`、`/api/sport/request` 实测；雷达型号（L1 或 L2）与点云帧率实测定档；充电桩随验证机同期下单，B2 桩随 B2 订单、P2 专项对接（交期逻辑见 §5）**；**自动回充 SKU 确认：EDU Plus（NX 拓展坞）+ 充电桩（整机随附 9A 快充，是否另购第二个待确认）；拓展坞 NX 版、二维码回充服务可启动列入到货验收**；**现场场景筛查（楼梯/坡道/沟槽/负障碍/金属反光/粉尘/网络），若目标客户含越障场景，2.5D 可通行性列二期（本期不做）；否则明确 P1-P3 只接平层** |
| **P1 原型打通**（MVP 阶段） | T+1 ~ T+3月（若 P0 顺延，整体后移） | **实机闭环（分层验收）**：必须=遥操作 → SLAM 建图 + 仿真/实机单点导航；争取=实机定点导航 → 返回充电点（导航到桩旁即算，不要求对接充电——对接为 P2 专项）；"网页看狗"上线；若时间不足，P1 顺延 2-4 周 | 仿真先行（TB3+Nav2 Quickstart 学概念；四足回归另用 Go2 模型，见 §8.5）；DDS 直连接入；twist_mux + sport 桥接节点（**Python 原型先行：unitree_sdk2_python/rclpy，C++ 化不在本期范围**）；**传感器时间戳对齐专项**（Go2+Nav2 第一坑，直接采用开源已验证方案：时钟对齐 + deskewed 点云）；**实测 LiDAR 话题频率与 `/utlidar/robot_odom`；验证 RMW 拓扑（进程级/domain bridge）；确定算力拓扑（外挂 x86 跑 Jazzy / Orin 仅推理服务，见 §10-19）**；研发 C 交付 Web 位姿/地图面板 |
| **P2 功能集成（MVP）** | T+3 ~ T+6月 | 办公区演示级巡检：**点位巡逻 + 2 项识别（人员入侵、数字表读数；数字表指数显表、走 OCR）+ 平台雏形（点位-任务-告警-报表）+ 自动回充（需 EDU Plus 的 NX 拓展坞＋充电桩：Nav2 回桩、二维码回充服务对接，不需外接雷达）** | **可见光云台：T+2 询价、T+3 阶段门判断后下单、T+4 前到货，机身相机够用则缓买（`purchase/index.md` §3.1）；双光云台留二期**；Simple Commander 巡检编排（参考官方 demo_inspection.py）；检测/OCR **首版在外挂 x86 上推理（CPU/ONNX），速度不够时再迁 EDU 板载 Orin**（**出厂 JP5.1.1/Ubuntu 20.04 不跑 Jazzy：迁移后推理以 TensorRT 服务形式部署（HTTP/gRPC/ZMQ），ROS 2 集成节点留在外挂 x86 的 Jazzy 侧；如坚持机载 Jazzy，须经风险评估刷社区 JP7.2，见 §10-19**；若最终选 X，则外接算力/地面站，见 §10-5）；**检测许可按 §3 方案落实**；**建立数据采集-标注-训练-评测闭环与相机-云台标定流程**；平台后端就位；仿真回归 + rosbag 回放体系由研发自建（用例归研发 C，流水线归研发 B）；**自动回充作为独立专项验证**；指示灯状态识别、指针表读数为争取项 |
| **P3 量产机改造（试点部署）** | T+8 ~ T+17月（验收后下单；A2 交期询价，排期待交期确认后复核） | 1 个真实客户现场（或演示厅复刻工厂）连续运行 ≥2 周；对照 **GB/T 44253-2024** 完成自测与风险评估（该标准为推荐性，制造业场景按"参照执行"；电力客户场景另加 **DL/T 1610-2016**——该标准仅适用于变电站/换流站巡检系统） | **现场机使用 A2 标准版（IP56，板载 x86 i7 运行导航、避障与识别；上装集成与质保留在厂商侧，见 `research/hardware/production.md`；充电桩与现场云台相机写进配置单，T+6 起询价；现场要求整机 IP67 或 A2 验证不通过时改用备选 B2 成套机）**；现场建图调参（金属反光专项：滤波+Denoise Layer+安装高度+人工修图）；WebRTC 遥控接管；MES/工单对接首例；WiFi6 漫游验证 |
| **P4 产品化**（超出本期） | T+12月~ | 可复制交付包：多机调度、行业模板、防爆型号评估 | — |

四足特有注意事项（P1-P3 全程有效）：
- 步速上限保守化（0.45 m/s 量级）、控制器 15 Hz、局部代价地图刷新率以实测为准（受点云帧率约束：**Go2 雷达存在型号年差异**——现产中文官网写 L2（360°×96°、周向 5.55 Hz、有效点频 64,000 点/s、采样 128,000），2023–25 批次/英文全球页/旧手册仍写 L1（360°×90°、有效点频约 21,600 点/s）；到货若为旧批次 L1，帧率与建图质量假设需整体下调；外接 Mid-360 典型 10 Hz。P0 到货后以 `ros2 topic hz` 实测帧率反推刷新率并确认雷达型号）；
- 身后目标需 pre-rotate，到点关闭最终姿态旋转（yaw_goal_tolerance 放开）；
- Wi-Fi 中继链路用独立 DDS Domain 与狗内部流量隔离；
- 楼梯/坡道在纯 2D 代价地图下会被当障碍——选场景优先平层；含楼梯则立项 2.5D 可通行性（elevation_mapping 方向，P4 立项）。
- Go2 官方手册明确不防水不防尘；P3 现场机换 A2 标准版（IP56，2026-12-01 定案），防护为软指标，不再要求整机 IP67。
- 续航与路线：Go2 EDU 2-4h（X 约 1-2h）、现场机 A2 空载 5h 以上/负载 25kg 3h 以上；P2 巡检路线按"单次任务 ≤ 续航 60% + 回充余量"设计，点位数量与任务分段在平台侧可配置。

## 7. 团队分工（5 人）

| 角色 | 人员 | 职责 | 要点 |
|---|---|---|---|
| 机载集成，后转感知与回充 | 研发 A | 整机/传感器/充电桩采购装机、速度链路与安全机制（twist_mux、sport 桥接、急停/避障/限速/区域管控）、传感器接入与时间戳对齐；T+3 起接感知集成（云台与相机标定、推理部署）与回充流程 | 定位为"集成工程师"而非"研发硬件"；需补 Linux/嵌入式基础 |
| 巡检平台与工具链 | 研发 B | 巡检平台（数据模型、告警/工单、报表）与最小页面、机器人-平台接口与机器人侧接入客户端、CI 与仿真回归流水线；MES/DCS 对接 | 公司老本行，差异化主战场 |
| **机器人软件（导航主线）+ Web 调试面板** | **研发 C（本人）** | 见 §8 | 主线为 nav/机器人软件（Python 切入）；仿真与 rosbag 回归用例归本人，流水线归研发 B；平台页面归研发 B |
| 产品 | 产品 | 场景与点位数据模型、客户调研、验收标准与验收把关、演示脚本 | 尽早绑定 1-2 个种子客户 |
| 负责人 | 领导 | 资源/预算、厂商商务、客户关系 | 尽早启动宇树/云深处商务通道拿实价 |

> **与 `plan/prompt.md` 分工的对照（2026-11-24 已与本人对齐、待负责人确认；`plan/prompt.md` 为只读原始需求，差异仅作对照）**：index 原定"另一名研发 + 本人负责软件（主要是 nav）"（`plan/prompt.md` 原文为"另外一个后端和一个前端"）；本人确认路线后（`plan/prompt.md` 背景段：Python/nav 切入、Web 仅兼顾调试页面），本方案曾按本人 2026-11-24 表态把 nav 与机器人软件划给本人、平台划给另一名研发；2026-11-27 用户确认改为三人均衡分工（见上表）：研发 A 管机载集成，研发 B 管平台与工具链，研发 C（本人）管导航与机器人软件；**分工仍须在 P0 由负责人书面确认**。sport 桥接用 Python 原型（**unitree_sdk2_python/rclpy 发 `/api/sport/request`**）；Nav2 插件与性能件不在本期范围，留待后续版本评估。**平台页面归属（2026-11-27 更新）**：巡检平台的最小页面由研发 B 兼任，量产机改造到货前补齐其余页面；本人只做调试面板（见 §10-18）。**`plan/prompt.md` 对照状态（2026-11-24 核查）：`plan/prompt.md` 背景段仍写"另外一个后端和一个前端负责软件（主要是 nav 导航）"、背景段另一处仍写"全栈-前端 react+后端 python"——两处均为原始需求的历史表述，按项目规则保持只读、不再同步；两文件并存时以本方案为准。**

| 阶段 | 研发 A | 研发 B | 研发 C | 产品 | 领导 |
|---|---|---|---|---|---|
| P0 | 主责采购装机、测试区网络；ROS 2 基础；T+1 起做识别预备 | ROS 2 基础；CI 与回归流水线；平台调研、数据模型与原型；机器人-平台接口文档初稿 | ROS 2 基础与环境；主责仿真、Nav2 配置；自测方案 | 主责需求/客户 | 主责商务 |
| P1 | 主责 bring-up、速度链路与安全机制（twist_mux、sport 桥接）、传感器接入与时间戳对齐；实机用例自测 | 维护 CI 与回归流水线；机器人-平台接口文档 T+3 冻结；实机支援 | 主责建图导航、nav 应用 + Web 调试面板；仿真与 rosbag 回归用例（自测） | 参与场景；验收把关 | 支持 |
| P2 | 识别线（云台集成、推理部署、标定）；回充流程；实机用例自测 | 主责平台与最小页面、机器人侧接入客户端；CI 运维 | 主责 nav 跟调、多点巡逻、巡检编排、边缘自治；仿真与 rosbag 回归用例（自测）；回桩定位精度 | 主责验收 | 支持 |
| P3 | 现场机接口、载荷与充电方案适配、现场硬件联调、识别补采验证、风险评估 | MES/工单对接、WebRTC 遥控接管、回归流水线迁移 | 主责 nav 调参（达到独立调参）、机器人抽象接口、现场软件联调、回归用例迁移 | 主责客户；验收把关 | 主责资源 |
| P4 | 支持；交付测试自测 | 主责平台产品化 | 个人算法线（自研插件练手，不占项目关键路径） | 主责行业模板 | 主责商务 |

> 本期不做 Nav2 插件级 C++ 定制与 2.5D 可通行性（涉楼梯场景列 P4 评估）；sport 桥接与导航应用以 Python/配置实现；研发 C P3 起自研插件只作个人算法线练手。
>
> **不设专职测试（2026-11-27 定案，团队 5 人）**：测试方案、仿真回归（headless CI）、rosbag 回放、实机验收用例与标准对照（GB/T 44253 为主，制造业参照执行；电力客户场景加 DL/T 1610）由研发自测承担——仿真回归与 rosbag 回放的用例归研发 C、流水线归研发 B，实机验收用例归研发 A；稳定验收期实机值守三人每周轮换；验收标准与验收由产品把关。机器人测试体系与传统软件差异大，需在自测中重新定义。

AI 视觉无专职算法岗的应对：首期只做成熟算法集成（检测+OCR+几何解算，均有开源先例与学术方案）；**检测模型许可二选一：Ultralytics Enterprise License 或 Apache-2.0 替代（D-FINE/RT-DETRv2/YOLOX；RF-DETR 仅 N–L 尺寸为 Apache-2.0）**；VLM 走 API；**同步建立数据采集-标注-训练-评测闭环（P2 前明确数据来源、标注人力与验收指标）**；指针表读数列为争取档（2026-11-27 定；行业现场误差普遍 ~5%，学术最优 <1%，工程化空间存在）。**感知集成节点（检测/OCR 推理、结果上报）由研发 A 以 Python 承接（P2 起；TensorRT Python 以交付机 JetPack 为准、Go2 出厂 JP5.1.1→TRT 8.5；推理以服务形式上板，ROS 2 侧在外挂机，见 §10-19）。2026-11-27 用户定案：感知集成改由研发 A 主责，研发 C 不再承担。**

## 8. 研发 C（本人）个人方案【重点】

### 8.1 定位：主线机器人软件（Python 切入），副线 Web 只做调试面板

- **主线（机器人软件，三阶段深入）**——本人已确认："通过 nav 算法（python）作为切入口，逐步慢慢掌握具身智能软件开发的方方面面，重点是算法相关的开发"（2026-11-24 表态，`plan/prompt.md` 背景段）：
  1. **P0-P2「ROS 2 Python 应用工程师」**：rclpy 节点、Nav2 配置/调参、BT XML、Simple Commander 巡检编排。技术事实校准（v1.6 网络核验）：Nav2 应用层可纯 Python（官方 nav2_simple_commander，Jazzy 有专页）；宇树官方另有纯 Python SDK（unitree_sdk2_python，DDS 直连、含 sportmode 示例）——**机器人侧集成不以 C++ 为前提，C++ 化是性能/可靠性优化项**；Go2 全栈 Python 化有社区先例（go2_ros2_sdk 即 Python/rclpy 实现）。
  2. **P2-P3「机器人软件全栈」**：任务级编排（py_trees/py_trees_ros，纯 Python、活跃维护、支持 Jazzy、apt 可装；Nav2 自身的 BT 引擎是 BehaviorTree.CPP，任务级编排不必与之绑定）、机器人抽象层接口定义、边缘自治链路联调。感知集成（检测/OCR 推理、数据闭环）自 2026-11-27 起由研发 A 主责，本人不承担（原列为本阶段内容）；回充流程同归研发 A，本人负责回桩定位精度。
  3. **P3-P4「算法深入」**：沿"Nav2 应用 → 源码/插件 → 导航算法"深入——精读 smac/mppi/rpp 插件源码 + 对应论文（P3），第一个自研 C++ 插件落地（P3 末-P4）。

  社区实测参考节奏：会写 ROS2 Python 节点 2-4 周；仿真跑通 Nav2 2-3 月；**独立配置调参 3-6 月**；写 C++ 插件 6-12 月。本人有真实项目驱动，条件优于多数自学者。**注意：P2（T+3 起）就要用 Nav2，届时可能尚处"跟调"而非"独立调参"；P2 前 3 个月以开源方案 + 厂商技术支持跟调，独立调参目标放 P3，第一个自研插件目标 P3 末-P4（与 §8.4 一致）。**
- **副线（Web，定位降为"兼顾调试页面"，`plan/prompt.md` 背景段）**：P1 交付"网页看狗 v0"（rosbridge + React 订阅地图/位姿/遥测，轻量调试面板）；**P2 起不再主责巡检平台前端/数字孪生/大屏——平台页面归研发 B（最小页面由研发 B 兼任，见 §7 注记与 §10-18）**。过渡期本人仅提供关键可视化组件支持与 Web 技术支持角色。
- **C++ 边界（两段式）**：Nav2 服务器插件（planner/controller/behavior/BT 节点）必须 C++（官方 pluginlib / BehaviorTree.CPP 机制）——本期不做项目内插件级 C++ 定制，C++ 只作个人技术储备，不占项目关键路径。本人 C++ 路线分两段：P0-P2 "够读会改"（每周 2-4h 随用随学，不必先系统学再上手，前 2-3 个月产出全部由 Python + BT XML + YAML 承担）；**P3 起升级为"能写"——以第一个自研插件（自定义 goal checker / progress checker 或简化 controller）为练手目标，服务个人算法线、不占项目关键路径**。

### 8.2 需补足的技术清单

| # | 技术 | 目标程度 | 学法 |
|---|---|---|---|
| 1 | Linux（Ubuntu 24.04） | 日常熟练 | 装环境过程即学习 |
| 2 | ROS 2 Jazzy | 熟写 Python 节点、launch、tf2、URDF 概念 | 官方 Jazzy 教程 + Articulated Robotics（部分章节已适配 Jazzy） |
| 3 | 机器人学概念 | TF 坐标变换、里程计、SLAM、代价地图——概念清晰 | Nav2 官方 Navigation Concepts 五篇 |
| 4 | Nav2 | 独立配置调参、BT XML、Simple Commander 巡检编排 | docs.nav2.org（官方教程覆盖到插件级；Simple Commander API 有 Jazzy 专页） |
| 5 | Python | 入门（已具备，`plan/prompt.md` 背景段）→ 熟练（rclpy、unitree_sdk2_python） | 项目驱动 |
| 6 | 前端新领域 | WebSocket 实时、Three.js、WebRTC 播放、urdf-loader | 即副线调试面板所需（范围收窄，深度按 §10-18 归属决策调整） |
| 7 | Docker | 会用（Nav2 官方 docker_dev 工作流） | 随环境建设 |
| 8 | C++ | 够读会改（P0-P2）→ 能写插件（P3-P4） | 随 Nav2 源码阅读渐进，P3 末以第一个自研插件为练手目标（个人技术储备） |
| 9 | **导航算法原理（本人长期主线）** | 概念清晰（P2 前，随 Nav2 使用建立）→ 能读源码（P3：精读 smac/mppi/rpp 插件 + 对应论文）→ 能改能写（P4：自研插件落地；Point-LIO/FAST-LIO、elevation_mapping 作横向对照） | Nav2 源码与官方材料（Smac/MPPI/RPP 有论文与 ROSCon 演讲，见 §11）+ CMU 栈（Point-LIO/FAR Planner，非 Nav2 对照）+ 以项目真实问题驱动（楼梯→可通行性、金属反光→定位鲁棒性） |
| 10 | **机器人软件全栈扩展（v1.6 新增，v1.7 修订，v1.15 收窄）** | 任务级编排：py_trees/py_trees_ros 会用；机器人抽象层接口定义（ROS 2 msg/srv + Python 适配层）；仿真回归与 rosbag 回放用例（CI 与回归流水线由研发 B 维护）。感知集成已于 2026-11-27 移交研发 A，不在本人清单 | py_trees_ros 官方教程（readthedocs，Jazzy 有 deb 包）+ ROS 2 官方测试与 rosbag2 文档 + 项目驱动 |

### 8.3 环境与学习计划（前 8 周，约 15h/周）

**练习环境**：先查工作机内存——**建议 32GB + NVIDIA 独显**（16GB 为下限；Win10 19044 恰好支持 WSLg，无余量）。**WSLg 下 Gazebo Harmonic 的 GPU 渲染仍有未关闭的上游内存泄漏（gz-sim #2873）与 GUI 崩溃 issue，不宜作为长期主力环境**：WSL2 仅作入门，P1 起建议双系统 Ubuntu 24.04（性能最优、与真机部署一致）；如用 WSL2，需 `.wslconfig` 限额并接受偶发崩溃。所有环境 Docker 化复现。

| 周 | 目标 | 产出物（对项目直接可用） |
|---|---|---|
| 1 | WSL2+Jazzy 安装、turtlesim 摸 node/topic/service/action | 环境搭建 wiki（内部） |
| 2 | 写第一个 ROS2 Python 节点（pub/sub/自定义 srv） | Python 包通过 colcon |
| 3 | launch/tf2/URDF；**并行启动副线**：rosbridge + React 订阅 /map、位姿、速度 | "网页看狗 v0" |
| 4 | 仿真闭环：Gazebo 差速小车 + RViz2 | 仿真演示 |
| 5-6 | Nav2 Quickstart → TB3 建图+单点导航；网页下发 goal | 仿真导航 + Web 控狗 |
| 7-8 | Simple Commander（官方 demo_inspection.py 巡检示例）；航点面板（followWaypoints） | 巡检航点面板 v0 |

> 本人 Python 已入门（`plan/prompt.md` 背景段），第 2 周起直接进入 rclpy 实战，不预留 Python 基础课时间；如卡壳再回补（官方 rclpy 示例 + 鱼香 ROS 论坛）。

> 8 周内建议插入 3 个半天专项：`rosbag2` 录制/回放分析、DDS/RMW 调试（`ros2 topic hz/info`、`ros2 doctor`）、相机-云台标定概念。这三项是 P1/P3 现场高频技能，纯靠项目驱动容易漏。

> **与 P1 的衔接**：第 5-8 周位于 P1 前半段（P1 = T+1~T+3 月），副线产出（网页看狗/航点面板）本身就是 P1 验收项，学习与交付同向；主线若被交付挤占，按"跟调"目标推进，独立调参目标放 P3（见 8.1 兜底安排）。

### 8.4 本人在各阶段产出

| 阶段 | 副线（Web 调试面板，非主线） | 主线（机器人软件成长线） |
|---|---|---|
| P0 | 环境搭建、技术调研参与、内部 wiki | WSL2 环境、官方教程、Python/rclpy 基本功 |
| P1 | 网页看狗 v0（地图/位姿/遥测、goal 下发）、Vizanti 地面站评估 | 仿真建图导航、实机跟随调参、学 DDS 直连配置、仿真回归与 rosbag 回放用例（sport 桥接与时间戳对齐自 2026-11-27 起由研发 A 主责） |
| P2 | 平台页面归研发 B（§10-18）；本人仅支持关键可视化组件（如 Three.js 3D 视图按归属决定参与深度）、WebRTC 视频接入的技术支持 | Nav2 配置调参与跟调、BT XML + Simple Commander 巡检编排、Python 任务节点、仿真回归与 rosbag 回放用例（自测；流水线由研发 B 维护）、回桩定位精度（**独立调参目标 P3 达成；P2 以开源方案 + 厂商支持跟调**） |
| P3 | 现场大屏/远程接管 UI 按归属决策参与、客户演示支持 | 现场建图/定位调参（金属反光处理）达到独立调参；机器人抽象层接口定义；任务级编排（py_trees_ros）；**启动算法线：精读 Nav2 源码（planner/controller 插件各一）+ 对应论文** |
| P4 | 多机监控/数字孪生按归属决策参与 | **第一个自研 Nav2 插件落地（个人算法线练手）；可通行性/elevation_mapping 调研（若涉楼梯）；Point-LIO/FAST-LIO 原理对照** |

### 8.5 核心资源（2026-11 已验证可访问）

- **官方**：docs.ros.org（Jazzy 教程，Beginner→Intermediate 全路径，含 Foxglove/VSCode+Docker 两篇 How-To）；docs.nav2.org（Quickstart → Configuration/Tuning Guide → Simple Commander → Groot2 → 插件教程，全链路；裸链会重定向 rolling，引用时带版本段如 /jazzy/）；gazebosim.org（ros_installation 配套表）。
- **进阶英文**：Articulated Robotics（articulatedrobotics.xyz/tutorials："Build a Mobile Robot" 系列已适配 Jazzy + Gazebo Harmonic；"Ready for ROS" 入门系列仍为 Foxy + Gazebo Classic，仅作概念参考；"从零搭机器人"最佳系列）；《A Concise Introduction to Robot Programming with ROS 2》2nd ed（CRC/Routledge 2025，配套仓库面向 Ubuntu 24.04 + Jazzy，含 BT 与 Nav2 内容；目录无独立 Nav2 章）。
- **中文**：鱼香 ROS 论坛（fishros.org.cn/forum，活跃，Humble 为主需对照版本）；古月居（guyuehome.com，ROS2 基础内容为主；**其 Go2 仿真多为社区问答帖，未形成官方系列**）；赵虚左《ROS2 理论与实践》视频（B 站，社区笔记流传）。
- **Web 侧**：roslibjs（npm 包 `roslib`）、foxglove_bridge（ROS 2 版已迁 foxglove-sdk，见 §10-17）、urdf-loader（注意不是 "urdf-loadr"）、参考开源项目 FastBot 系列（legalaspro/fastbot 与 fastbot_nav2_web 均已核验存在，ROS2+Nav2 的 web 导航界面；fastbot README 中克隆地址 fastbot-ros2-docker 为旧名，现仓库名 fastbot）。
- **四足对接参考（已核验存在）**：abizovnuralem/go2_ros2_sdk（**Python/rclpy 实现**——Go2 全栈 Python 化先例，WebRTC/CycloneDDS 双连接、slam_toolbox+Nav2、多机）；jizhang-cmu/autonomy_stack_go2（**需 Go2 EDU**，Point-LIO + FAR Planner + local planner，非 Nav2 栈，Unity 仿真）；legubiao/quadruped_ros2_control（**Jazzy 默认分支**，Gazebo Harmonic + MuJoCo + **Isaac Sim 均已支持**（Isaac Sim 2025-05-20 完成，README Todo 仅剩 OCS2 perceptive locomotion demo），Go2 sim2real；作者注明 CycloneDDS 与 unitree_sdk2 冲突需切 FastDDS）；fishros/simdog（Go2 Gazebo 仿真入门；Humble + Gazebo Classic 项目，Jazzy 下仅作参考）；anujjain-dev/unitree-go2-ros2（CHAMP 控制器，SLAM/Nav2 未完全打通）。
- **Python 切入专项资源（v1.6 新增，均已核验）**：宇树官方 unitree_sdk2_python（纯 Python DDS SDK，github.com/unitreerobotics/unitree_sdk2_python，含 helloworld/sportmode 示例，DDS 直连不依赖 ROS2）；Nav2 Simple Commander API 官方文档（docs.nav2.org Jazzy 版有专页，BasicNavigator：followWaypoints/goToPose/goThroughPoses 等）；py_trees/py_trees_ros（splintered-reality 维护，纯 Python 任务级行为树，活跃维护、支持 Jazzy，`ros-jazzy-py-trees-ros` deb 可装）；Jetson TensorRT Python 绑定随 JetPack 自带（以交付机为准：Go2 出厂 JP5.1.1→TRT 8.5、JP6.2→10.3、JP7.2→10.16；注意仅在系统 Python 的 dist-packages 中，venv 需 `--system-site-packages`）。
- **注意**：原稿引用的 `dancher00/go2-nav2-wifi` 未检索到公开仓库，已删除；如确有私有/改名仓库，请在补链接后再引用。
- 避坑：官网快照价与降价报道不一致（Go2 系列 2026 年有降价），一切价格以官方渠道为准；教程多停在 Foxy/Humble + Gazebo Classic，"概念可迁移、命令有出入"，需对照 Jazzy/Harmonic 文档。

## 9. 风险与应对（Top 13）

| # | 风险 | 应对 |
|---|---|---|
| 1 | 误购 AIR/PRO 无法二开；X 接口不足以支撑 P2 | 优先 EDU；X 仅在拓展坞/供电/话题/充电桩书面确认后考虑；下单前与宇树书面确认二开范围 |
| 2 | 传感器时间戳不齐毁掉建图（Go2+Nav2 第一坑） | 直接采用开源已验证方案（时钟对齐 + deskewed 点云），P1 专项验证 |
| 3 | 宇树官方未测 Jazzy（测试矩阵停在 Foxy/Humble）；CycloneDDS 与 unitree_sdk2 存在 RMW 冲突先例 | msg 源码编译可用 + 社区项目先例 + DDS 直连与发行版无关（协议层）；**P1 实测 CycloneDDS/Fast DDS 拓扑，必要时用 domain bridge 或统一 RMW**；保留开发机层面降级 Humble 的 Docker 兜底预案（**注意：Humble 官方配套仿真为 Gazebo Fortress，启用兜底需连带切换或源码编 ros_gz Harmonic**） |
| 4 | 金属厂房激光反光 → 幻影障碍 | 建图期专项处理：滤波 + Denoise Layer + 安装高度调整 + 人工修图；P3 前现场实测 |
| 5 | 场景含楼梯时纯 2D 导航不够 | 选客户场景优先平层；含楼梯则立项 2.5D 可通行性（P4 立项，本期不做） |
| 6 | 断网/弱网 | 边缘自治架构为前提；WiFi6 漫游 P3 验证 |
| 7 | Foxglove 闭源演化（2024 年最后开源版，2.x 起闭源） | 仅作调试工具；面向客户的可视化走自研 Web |
| 8 | 无算法岗，AI 识别深度受限；数据/标定缺失会让读数误差无法收敛 | 首期只做成熟算法集成；VLM 用 API；**P2 前建立数据采集-标注-训练-评测闭环与相机-云台标定流程**；指针表读数列为争取档 |
| 9 | **YOLO 系检测为 AGPL-3.0**，闭源商用交付触发开源义务 | 二选一：购买 Ultralytics Enterprise License；或改用 Apache-2.0 检测器（D-FINE/RT-DETRv2/YOLOX 全量；RF-DETR 仅 N–L 尺寸）。交付前做依赖许可证扫描；**注意 D-FINE/RT-DETR 的 Objects365 预训练权重上游许可未明确，优先用 COCO 权重或自训权重** |
| 10 | **平台页面集中到研发 B + 本人学习曲线**（巡检平台最小页面由研发 B 兼任，量产机改造到货前补齐其余页面；nav 独立调参社区经验需 3-6 月，P2 可能尚处"跟调"） | 平台页面范围按最小页面收口（§10-18）；过渡期本人仅交付调试面板与关键可视化组件支持；Nav2 深度问题以开源方案 + 厂商技术支持应对；P3/P4 插件与性能件按个人进度排期，不占项目关键路径 |
| 11 | **自动回充/充电桩集成**（P2 节点；官方有现成的二维码回充服务，但**要求 NX 拓展坞、只能覆盖"桩前对接"最后一段，成败取决于到桩前的定位精度和实测成功率**） | P2 单独立项：回桩定位精度、对接成功率、异常恢复（`aruco_failed` 后重启）、碰撞/火灾安全；P0 采购锁定 EDU Plus（NX 拓展坞）+桩+快充，合同写入拓展坞为 NX 版与回充验收项；兜底为 Nav2 到桩前固定点＋`StandDown()` 或人工放桩 |
| 12 | **现场机采购与落地**（A2 标准版；2026-12-01 定案，备选 B2 成套机） | T+6 起询价并书面确认板载 i7 规格、充电桩对接方式、上装安装、交期与保修边界，验证机 MVP 验收（T+8）后下单；现场要求整机 IP67 或 A2 验证不通过时改用备选 B2 成套机 |
| 13 | **机载 ROS 发行版错配**：Go2 出厂 JP5.1.1/Ubuntu 20.04（ROS 2 Foxy），Jazzy 无 20.04/22.04 官方二进制；Unitree 不官方支持自刷 Jetson | 默认"外挂 x86 跑 Jazzy 与首版推理 + Orin 仅预留 TensorRT 提速"；如需机载 Jazzy，仅走社区 JP7.2 并书面接受非官方/保修/热功耗风险（见 §10-19） |

## 10. 未决事项与核验结论（待补充后修订本方案）

1. 巡检业务优先级排序（测温/异音/漏液/安全识别等）→ 影响二期载荷清单；本期识别项已定（必须：人员入侵、数字表读数；争取：指示灯、指针表读数，2026-11-27）。
2. 目标行业与客户（是否化工等防爆场景）→ 影响二期本体型号。
3. 整机预算上限与 MVP 交付硬性时间节点 → 影响里程碑压缩空间。
4. 四足/二足是否存在内部既定倾向或客户指定 → 本方案按四足定案。
5. 验证机最终档位（**已定：EDU Plus，不含外接雷达，NX 拓展坞**，2026-11-26）。X 的关键约束：8 核 CPU + 8000mAh、无 Orin、无深度相机、无足端力，且官网规格表 X 列"高算力模组 ○"（拓展坞为 EDU 级；RobotShop X 页混入 EDU 参数、不可靠不作依据；其标注的 X 充电桩兼容性与官网规格表 ● 一致，X 可手动放桩，自动回充做不到——二维码回充服务要求 NX 拓展坞，X 无拓展坞）。若坚持 X，须书面确认拓展坞（含 16-60V DC 供电输入）/拓展坞 12V·3A 与 5V·3A 输出/网口/LiDAR 与 odom 话题/sport API/充电桩，并接受 P2 走"外接算力/地面站"路径、放弃自动回充；否则直接升 EDU（与 X 差价约 1.5-2 万，按不含外接雷达的 EDU 44,999–49,999 计；外接雷达本期不买）。
6. 待询价清单：Go2 X/EDU 实价（官网 EDU 为"联系销售"，渠道价见 §5）、现场机 A2 标准版与 A2 智能自主充电桩（整机经销商价 ¥129,900，单一渠道；充电桩询价）、备选 B2 成套（询价）、可见光云台（国内价，P2 采购）与双光云台（二期）、现场云台相机（随现场机配置单，含安装走线）；**X30 官方防护为 IP67（个别中文稿写 IP66，以官网为准）**；Go2 X "◕ 半支持"精确范围（拓展坞、供电、话题、充电桩逐项书面确认）。
7. 宇树 SDK 对 ROS2 Jazzy 的官方支持计划（可向宇树销售/支持渠道询问）。
8. DialBench/RPM-10K 基准：**核心数字已核实**（Acc_ε 62.4% 为量程归一化误差≤1% 口径、Acc_θ 70.9% 为角度 Rel<0.05 口径；MRLM 为论文提出的模型，**8.7B 参数未独立核到**，引用以论文为准；arXiv 2511.21982 v1 未经同行评审）。对外引用需注明基准、误差定义与模型条件。
9. **已确认**：Nav2 官方 "Robots Using" 列表含 Go2/G1（docs.nav2.org）；该论据保留。
10. **Jazzy→Lyrical 迁移 gate**：Jazzy EOL 2029-05，产品生命周期更长；2027 Q2 评估 Lyrical LTS（2031-05）迁移成本（Nav2 对应版本、Gazebo Jetty、ROS 2 包兼容性）。
11. **RMW 拓扑**：确认机器人侧/平台侧进程分别使用 CycloneDDS/Fast DDS 的边界与 domain bridge 方案；P1 实测。
12. **现场机采购里程碑**：现场机为 A2 标准版（2026-12-01 定案，备选 B2 成套机，见 `research/hardware/production.md`）；T+6 起询价，**验证机 MVP 验收（T+8）后下单**；A2 交期未查到，到货 T+10~T+11、整体 T+14~T+17 沿用 B2 时期按 8-12 周的估算，待交期确认后复核；**若客户现场节点提前，需相应提前下单或接受节点顺延**。A2 板载用户开发单元为 x86 i7（出厂 Ubuntu 22.04，官方写明可部署用户程序），Jazzy 走容器或重装系统，型号、内存与保修影响待厂商书面确认；外挂 x86 不上现场机。原"B2-W 2025H2 后出厂 Ubuntu 22.04"未在所引来源中找到，已删除。
13. **数据与标定**：P2 前明确识别项验收指标（mAP/召回/误报率/读数误差）、数据采集/标注人力、相机-云台-雷达外参标定流程。
14. **GB/T 44253-2024 适用口径**：GB/T 推荐性标准，制造业场景"参照执行"；P3 前完成风险评估与验证记录；电力客户另加 DL/T 1610。
15. **多机与网络预留**：平台数据模型从 P2 起预留 robot_id、地图版本、任务队列、告警归属；WiFi6 漫游（802.11r/k/v）、MES/DCS 协议（OPC UA/Modbus）、OT/IT 隔离与等保在 P2 前出方案。
16. **Go2 标配雷达型号待实机确认（v1.3 新增，v1.9 修正）**：现产中文官网写 L2（360°×96°、有效 64,000 点/s、采样 128,000），2023–25 批次/英文全球页/旧手册写 L1（360°×90°、有效约 21,600 点/s）——属型号年差异，非"中文写 L1、海外写 L2"的方向性矛盾。P0 到货实测型号与帧率；若为旧批次 L1，下调局部代价地图刷新率预期、评估建图质量，必要时提前启动外接雷达（Mid-360）采购评估。
17. **foxglove_bridge 迁移确认（v1.4 新增，v1.9 更新）**：ROS 2 版已并入 foxglove/foxglove-sdk（旧仓 Foxglove/ros-foxglove-bridge 现仅 ROS 1、维护模式）。已核验 Jazzy 包 3.4.x（当前 3.4.3，2026-07-22）在发，P0 装机复验即可；若异常则改用 foxglove-sdk 的 WebSocket bridge，并重估 §3 Web 行 foxglove_bridge/rosbridge 分工。
18. **平台前端归属（v1.6 新增）**：本人路线调整为"机器人软件主线 + Web 仅兼顾调试页面"后，巡检平台 Web 前端（点位/任务/告警/报表界面、大屏、数字孪生）原无明确承接人。**2026-11-27 更新：按三人均衡分工，最小页面（点位-任务-告警-报表）由研发 B 兼任，量产机改造到货前补齐其余页面；外包不再需要；分工待负责人书面确认**。过渡期本人仅交付调试面板（网页看狗）与关键可视化组件支持。该分工影响 P2 平台雏形的交付范围与 §9 风险 10。
19. **机载算力与 ROS 发行版方案（v1.7 新增）**：Go2 EDU 出厂 JetPack 5.1.1 / Ubuntu 20.04（ROS 2 Foxy），Unitree 官方不支持自刷 Jetson；ROS 2 Jazzy 官方二进制仅 24.04（22.04 无官方包）。社区 `legion1581/unitree-jetpack` 的 go2 分支可刷 JP6.2.2（22.04）/JP7.2（24.04，JetPack 7.2 自 2026 年中起支持 Orin），但非官方、需重装 Unitree 栈、存在热/功耗与保修风险。**P0 决策（建议）**：P1-P2 采用"外挂 x86 计算机跑 Jazzy 与首版推理 + 本体主控 Orin 仅预留 TensorRT 提速"（拓展坞 Orin 另跑厂商二维码回充服务，见 §10-20）；P2 末评估是否刷 JP7.2 实现机载 Jazzy；P3 上现场机 A2 后用其板载 x86 i7（出厂 Ubuntu 22.04，Jazzy 走容器或重装，待确认），外挂 x86 不上现场机。方案取舍与影响见 §9-13。**补充约束（2026-11-26）：拓展坞自带 SDK 与系统不要改动**——官方二维码回充服务是链接拓展坞自带 SDK 的预编译程序，升级 SDK 或刷机后回充程序会因动态库不匹配而无法启动（官方文档有对应报错与恢复步骤）。

20. **回充方案（2026-11-26 定案）**：回桩用我们自己的 Nav2（机身雷达点云）+ 桩前最后一段用官方"二维码回充服务"（只用前置相机，`/aruco_cmd` 触发，`/aruco_state` 反馈，要求 NX 拓展坞，不需外接雷达）；外接雷达本期不买；宇树 SLAM 导航服务（必须配官方购入的 Mid-360/XT16）官方只面向教育科研、限静态室内 25m×25m、连续使用不超过 30 分钟，不采用。细节与出处见 `research/hardware/charge.md`。待实测：到桩前的定位精度、回充成功率；待确认：L1 标定板与二维码能否同装、趴桩时是否关自带避障。

## 11. 主要来源（备查）

**一手核验**：
- ROS 2 发行版/EOL：https://endoflife.date/ros-2 （2026-07-26 更新）
- 宇树 unitree_ros2 README（测试矩阵/CycloneDDS 配置/192.168.123.99）：https://github.com/unitreerobotics/unitree_ros2
- 宇树 Go2 官网（配置/价格；**现产中文页写 L2（360°×96°/64,000 点/s），英文全球页与 2023–25 批次/旧手册仍写 L1——型号年差异**）：https://www.unitree.com/cn/go2 ；英文页 L1：https://www.unitree-robot.com/go2/index.html
- 宇树 L2 参数（周向 5.55 Hz、有效点频 64,000/采样 128,000 点/s；官方提供"仅 L2+内置 IMU 跑 POINT-LIO"开源方案）：https://www.unitree.com/cn/mobile/L2
- 宇树 Go2 官方用户手册（"不防水、不防尘"原文；Manualslib Go2 EDU 手册第 26/44 页可直接引用）：https://static.generation-robots.com/media/Go2-User-Manual.pdf
- RobotShop（美国经销价/规格；**Go2 X 页混入 EDU 参数，仅价格可参考**）：https://www.robotshop.com/products/unitree-go2-x-robotic-dog 、https://www.robotshop.com/collections/unitree-b2-robots ；宇树官方海外商店（B2 挂 $100,000 占位价、Go2 文案写 L2）：https://shop.unitree.com
- Go2 拓展坞/载荷（第三方整理；EDU 级，Orin Nano 40/Orin NX 100 TOPS）：https://indrorobotics.notion.site/Payload-1d61bb7999b280df802bc81a8a2cbc0c
- GB/T 44253-2024《巡检机器人 安全要求》：https://openstd.samr.gov.cn （现行，2025-02-01 实施；GB/T 推荐性，制造业参照执行）
- Gazebo 发布与 EOL（Harmonic Sep 2023–May 2029、Jetty May 2031）：https://gazebosim.org/docs/all/releases/
- ROS 2 Jazzy 安装平台（官方二进制仅 Ubuntu 24.04）：https://docs.ros.org/en/jazzy/Installation.html
- Go2 EDU 出厂 JetPack 5.1.1 / 社区 JP 升级：https://github.com/legion1581/unitree-jetpack 、https://robolegion.com/unitree-go2-edu-jetpack-6-2-1-update/
- JetPack 7.2（Orin 支持、Ubuntu 24.04、TRT 10.16）：https://developer.nvidia.com/embedded/jetpack
- 社区 JP6.2.2 部署先例（Go2 EDU Orin NX）：https://github.com/OpenBMB/MiniCPM-Robot/blob/main/MiniCPM-RobotTrack/docs/JETPACK6_UPGRADE.md
- rmw_zenoh Jazzy 二进制与 Tier 状态（非 Tier-1）：https://discourse.openrobotics.org/t/rmw-zenoh-binaries-for-rolling-jazzy-and-humble/41395
- Go2 EDU/Plus 算力 SKU（Nano 40 / NX 100 TOPS）：https://www.k-robotic.com/blogs/product-support/unitree-go2-buyer-guide
- B2 用户开发机（x86 i7/Ubuntu 20.04；集成商 legacy 页，页面无 22.04 口径，2026-12-01 核对）：https://westonrobot.github.io/docs-legacy/robot_user_guide/unitree/b2.html
- 宇树 A2 开发指南（《关于A2》《用户开发单元说明》《快速开发》《雷达服务接口》《SLAM与导航服务接口》《里程计服务接口》《自定义上装说明》《接触式充电板使用说明》，2026-12-01 直取）、官网 A2 页与 A2 智能自主充电桩页：正文地址见 `research/hardware/production.md` §8；A2 经销商参考价见中关村在线 https://sh.zol.com.cn/1166/11663565.html （2026-04-17）
- RF-DETR 许可证（N–L Apache-2.0、其余 PML 1.0）：https://docs.roboflow.com/models/model-licenses

**官方文档**：
- Nav2：https://docs.nav2.org （支持矩阵、Simple Commander；MPPI 足式口径见下方 MPPI 条目）；Robots Using（含 Go2/G1）：https://docs.nav2.org/robots_using/
- Ultralytics 许可（AGPL-3.0 / Enterprise）：https://www.ultralytics.com/license
- Gazebo 版本/EOL：https://github.com/gazebosim/docs/blob/master/tools/versions.md ；ros_gz 兼容矩阵：https://github.com/gazebosim/ros_gz
- ROS 2 教程：https://docs.ros.org/en/jazzy/Tutorials.html
- 宇树官网（Go2 四档功能表/A2 与 B2 参数/巡检方案）：https://www.unitree.com/cn/go2 、/cn/A2/ 、/cn/b2 、/cn/A2/ChargingDock/ 、/mobile/industry/electricity
- Go2 充电桩与回充（2026-11-26 复核）：官方《二维码回充服务》https://support.unitree.com/home/zh/developer/Aruco_Recharge 、《SLAM 导航服务接口》https://support.unitree.com/home/zh/developer/SLAM%20and%20Navigation_service 、《附加设备》https://support.unitree.com/home/zh/developer/Payload ；经销商 http://www.jingtianrobots.com/index.php?id=1715 、https://www.generationrobots.com/en/404231-go2-docking-station.html
- 宇树激光雷达点云话题（rt/utlidar/cloud、rt/utlidar/cloud_deskewed 等）：https://support.unitree.com/home/zh/developer/LiDAR_service ；`/utlidar/robot_odom` 出自里程计服务（该页未列），佐证：OpenMind Go2 文档、MyBotShop 论坛、GitHub Unitree-Go2-Robot/go2_robot#41——固件/型号间可用性有波动，P0 实机确认
- MPPI motion_model 取值（仅 DiffDrive/Omni/Ackermann；"足式可用"为宣传口径。一手核验源为 rosindex Jazzy 快照与 docs.nav2.org——navigation2 发行分支已由 jazzy-devel 改名 jazzy，且该分支尖端已无 nav2_mppi_controller/README.md，旧路径 404 勿再引用）：https://index.ros.org/p/nav2_mppi_controller/ 、https://github.com/ros-navigation/navigation2 ；ROSCon 2023 "On Use of Nav2 MPPI Controller"：https://roscon.ros.org/2023/talks/On_Use_of_Nav2_MPPI_Controller.pdf
- 云深处官网与 X30 方案 PDF：https://www.deeprobotics.cn
- NVIDIA Jetson Benchmarks：https://developer.nvidia.com/embedded/jetson-benchmarks

**开源参考项目**：
- abizovnuralem/go2_ros2_sdk（WebRTC/CycloneDDS、slam_toolbox+Nav2）
- jizhang-cmu/autonomy_stack_go2（Go2 EDU、Point-LIO+FAR，非 Nav2 栈）
- legubiao/quadruped_ros2_control（Jazzy 默认分支；Gazebo Harmonic/MuJoCo/Isaac Sim 均已支持）
- fishros/simdog、anujjain-dev/unitree-go2-ros2（Go2 Gazebo 仿真参考）
- SteveMacenski/slam_toolbox、ros-navigation/navigation2（releases）

**市场与行业**：
- 国网 2026 集采（5000 台四足/15 亿）：界面新闻独家报道（2026-04-24，独家获悉国网《2026 年具身智能发展规划》内部文件）https://www.21jingji.com/article/20260424/herald/abac2b8e109194f0038522f2cbcab87d.html ；财联社 https://www.cls.cn/detail/2354279 系同稿转载——单一信息源，多家转载不构成独立佐证
- 巡检成本口径：巡检员年均成本约 30 万、机器狗 50 万–100 万（国网《2026 年具身智能发展规划》口径，界面新闻 2026-04-24）：https://www.21jingji.com/article/20260424/herald/abac2b8e109194f0038522f2cbcab87d.html ；咸亨国际口径（2026 年目标 100 台、平均单价 90 万–100 万，界面新闻 2026-05-19 专访）：https://www.jiemian.com/article/14446539.html
- 电力巡检机器人中标格局（按中标包数 CR4≈48.8%；**图表明确标注"时间范围为 2018–2020 年合计"**；同文按中标金额口径 CR4≈58.2%，勿混用；该组金额口径数字另见于东方财富 2024-12 文，是否为华经同文待回查）：华经产业研究院 https://m.huaon.com/channel/trend/870356.html（转载版图表注 2018–2020 合计：https://www.sohu.com/a/584076309_120942209）
- 七腾-巴斯夫合作备忘录（2026-04-02）：巴斯夫官方新闻稿 basf.com；七腾"IIB T4 Gb"防爆等级：原引中新网重庆 2024-04 https://www.cq.chinanews.com.cn/fgs/2024/0415/16-6598.html ——**2026-11-24 复核未检索到直接来源，待回查、待厂商确认**
- 宇树收入结构（2025 全年营收：人形 51.78%、四足 41.62%；下游结构为招股书 2025 年 1-9 月口径）：宇树招股书（上交所披露，营收 16.99 亿）与浦银国际研报为准；36 氪/智东西转述（数字在图表、营收口径 17.08 亿与招股书不一致）：https://eu.36kr.com/zh/p/3738412716458246
- Go2 2026-06 降价（Air 8,997/Pro 15,600，淘宝客服口径；官网现页仍 9,997/18,600）：https://finance.sina.cn/2026-06-18/detail-inicvfct3309747.d.html
- VLM 读表基准 RPM-10K：arXiv 2511.21982（2025-11）
- 传统路线精度：Measurement 2023/2025、IEEE Sensors Journal 2024、科技日报 2025-08（通辽电厂 ~5%）
- 应急管理部《化工园区安全风险智能化管控平台建设指南（试行）》2022-02

**其他**：DL/T 1610-2016《变电站机器人巡检系统通用技术条件》、DL/T 1637-2016《变电站机器人巡检技术导则》（名称经行业标准信息服务平台备案公告 2017 年第 3 号确认）；cartographer 停维：cartographer 仓库 README（无新开发）；robot_localization 维护状态：官方 CHANGELOG 显示仍在维护（2026-03 合并 EKF/UKF lifecycle 支持 #959；具体版本号以 CHANGELOG 实时为准）；继任者讨论（fuse / FusionCore）；楼梯/四足：Nav2 2D costmap 对楼梯/负障碍的限制（社区讨论；原引 issue 编号待核）。

> 注：调研中标注"未验证/未直接核验"的条目（部分价格、个别案例数据、七腾 IIB T4 认证口径）不作为本方案决策的唯一依据，落采购决策前需向原始来源二次确认。

---

*方案版本记录：v1.0（2026-11-23 确认）——基于 4 路并行调研与关键事实一手核验产出。v1.1（2026-11-23 复核修订）——修正 4 处事实/口径，补充 Go2 X 算力约束及 2 项待核事项。v1.2（2026-11-23 二次复核修订）——①验证机档位改为"EDU 推荐、X 需书面确认拓展坞/供电/话题/充电桩"；②补充 YOLO AGPL 许可风险与 Apache-2.0 替代；③修正 Go2 LiDAR 口径（全系 L2、周向 5.55 Hz，删除"L1 11 Hz"）；④robot_localization 版本改为 3.10.0；⑤修正咸亨成本论据与宇树收入口径；⑥补充研发流程缺口、人员分工差异、预算/数据闭环/标定/RMW 拓扑/B2 采购等风险；⑦修正四足参考项目引用（删除未检索到的 dancher00/go2-nav2-wifi）；⑧关闭 Nav2 用户列表、RPM 62.4%、X30 IP67 三项待核。v1.3（2026-11-24 三次复核修订，基于 4 路并行事实核验：版本/EOL、宇树硬件与 SDK、标准/市场/许可证、学习资源与仓库）——①修正 MPPI 表述（motion_model 仅 DiffDrive/Omni/Ackermann、无 Legged 取值，足式按 DiffDrive 配置）；②推翻 v1.2-③ 的"全系 L2"口径（中文官网正文/2023 手册/RobotShop 均写 L1，仅海外商店文案写 L2，厂商页面自相矛盾——型号以 P0 到货实测为准，新增 §10-16）；③删除"RobotShop 写 X 不支持拓展坞"错误引用（该页不可靠，以官网规格表为据，X 充电桩兼容性风险降级）；④修正 B2 美国价格（RobotShop $76.9k–$94.6k，删除无出处的 $85.8k/$180k，国内"43 万起"标记无来源待询）；⑤"Point-LIO/FAST-LIO 需外接雷达"改为"机载可直接跑（官方 L2+IMU/CMU L1+IMU 先例）、外接为增强项"；⑥"sport_bridge"改为通用表述（/api/sport/request 为话题非服务）；⑦更新 robot_localization 维护状态（Jazzy 线 3.8.4、master 4.0.0，均 2026-11-02，含 lifecycle）；⑧修正引用口径：宇树收入结构（区分全年营收与招股书 1-9 月下游口径）、国网集采与咸亨系同稿单源、CR4 统计期改注 2021/2022（华经）、咸亨"3 年人工成本"系推算；⑨关闭待核项：X30 IP67、RPM-10K 8.7B、fastbot_nav2_web、七腾 IIB T4 Gb（有公开报道）、Foxglove 免费层（3 席位/10GB/5 设备/1 项目）；⑩P0/P1 补可执行性细节（EDU 必含 Orin 选配、留 4-6 周交期缓冲、充电桩采购时点后移 P1、P1"返回充电点不要求对接"）、§8.3 增学习-P1 衔接说明；⑪同步 §11 来源（手册 PDF 直链、robot_odom 话题出处、MPPI 证据链、华经/巴斯夫/中新网、RobotShop 与官方商店链接、AR 系列细分、simdog 版本注记、docs.nav2.org 版本段提醒）。v1.4（2026-11-24 四次复核修订——对照 `plan/prompt.md` 修订版 + 4 路并行网络复核约 50 项声明，40 余项一手确认：endoflife.date/Gazebo versions.md/REP-2000/unitree_ros2 README/宇树中英文官网与经销商手册/RobotShop/openstd 与行业标准备案/arXiv 2511.21982/上交所上市公告书/各 GitHub LICENSE 与 README）——①§2-1"投资回收期约 2 至 3 年"归因改国网《规划》文件测算（30 万/100 万仍为咸亨口径）；②§2-2/§11 华经 CR4 统计期改注"原文未标注统计窗（2023-02 发布、基期 2021）"并加注按中标金额口径 CR4≈58.2% 防混用；③§3 中间件行修正来源归因（README 无 Domain 0/ROS_DOMAIN_ID 表述、系 ROS 2 默认值；QoS best_effort 为社区口径；补宇树侧 CycloneDDS 0.10.2）；④foxglove_bridge ROS 2 版迁至 foxglove/foxglove-sdk（§3/§8.5 注记 + 新增 §10-17）；⑤§5 EDU 行 D435i/拓展坞改"选配"口径、12V/5V 供电改注为本体接口（拓展坞自身 16-60V DC 输入，§10-5 同步拆分）；⑥§5 载荷补 AIR≈7kg 例外（X/EDU 极限约 12kg）；⑦§5 B2 RobotShop 价格加注"合集页未直接核验、$94.6k 归属不一，以实时页为准"；⑧§11 MPPI 证据链路径更新（发行分支改名 jazzy、README 迁 rosindex/docs.nav2.org）；⑨§8.5/§11 quadruped_ros2_control Isaac Sim 改注 Todo 路线图；⑩§11 DL/T 1637-2016 补全名称《变电站机器人巡检技术导则》。复核确认 v1.3 关键修订全部成立（CMU 栈仅机载 L1+IMU、L1/L2 中外矛盾、Go2 四档价格与 X 规格限制、B2 全规格、GB/T 44253-2024、全部检测模型许可证、DialBench 三数字、宇树 16.99 亿/51.78%/41.62% 口径、Foxglove v1.87.0 与免费层、Nav2 1.3.13 与 Robots Using 含 Go2/G1、robot_localization 三版本、Jazzy 默认 RMW=Fast DDS 等）。`plan/prompt.md` 背景段自述矛盾与"算法 vs 应用"定位差异两项待用户表态，§8 未改动。v1.5（2026-11-24 五次修订，基于本人两项表态）——①`plan/prompt.md` 背景段"目前是基本掌握"确认为笔误、实为"目的是"（背景段"皮毛"为真实基线），`plan/prompt.md` 已同步改正，§8 入门基线维持不变；②本人确认目标为"从 nav 导航算法切入具身智能算法领域"：§8.1 B 轨改为"近期应用工程师（P0-P2）→ 长期算法线（P3 起：源码→插件→算法）"，C++ 边界拆为两段（P0-P2 够读会改、P3 起能写）；③§8.2 新增第 9 项"导航算法原理"（Nav2 源码/论文 + CMU 栈对照 + 项目问题驱动）；④§8.4 P3/P4 B 轨补算法里程碑（P3 精读源码与论文、P4 第一个自研插件落地）；⑤项目分工不变——深度定制仍以 C++ 后端为主力，算法线为个人成长线、不占项目关键路径。v1.6（2026-11-24 六次修订，基于本人确认"通过 python（ROS2/Nav2）切入、逐步掌握具身智能软件开发方方面面、重点是算法、Web 仅兼顾调试页面"——`plan/prompt.md` 背景段；关键事实经网络核验）——①§8.1 重构：取消"A 轨前端主线/B 轨导航"双轨结构，改为**主线三阶段**（P0-P2 ROS 2 Python 应用工程师 → P2-P3 机器人软件全栈 → P3-P4 算法深入）+ **副线 Web 降为调试面板**；②技术事实核验补入：Nav2 应用层可纯 Python（nav2_simple_commander，Jazzy 官方专页）；宇树官方纯 Python SDK unitree_sdk2_python（DDS 直连，sport 桥接可 Python 原型先行）；py_trees/py_trees_ros 纯 Python 任务级编排（活跃维护、支持 Jazzy）；Jetson TensorRT Python 绑定随 JetPack 自带（JetPack 6.x→TRT 8.6/10.x，venv 需 --system-site-packages）；go2_ros2_sdk 为 Python/rclpy 实现（Go2 全栈 Python 化先例）；Nav2 插件/BT 节点仍必须 C++（pluginlib/BehaviorTree.CPP）；③§8.2：#5 Python 基线改"已具备入门"（`plan/prompt.md` 背景段），新增第 10 项"机器人软件全栈扩展"（任务编排/感知集成）；④§8.3：A/B 轨措辞改主线/副线，补 Python 入门注记；⑤§8.4 按主线/副线重排：P1 增 Python 版 sport 桥接原型，P2 起感知集成（检测/OCR Python 推理节点）纳入本人主线，平台前端/大屏/数字孪生改为"按归属决策参与"；⑥§7：分工表与阶段矩阵同步（nav 归本人主责，与 `plan/prompt.md` 背景段原意对齐，"与 index 初设差异"注记关闭）；AI 视觉段落明确感知集成节点由本人 Python 承接（P2 起）；⑦§9 风险 #10 重写为"平台前端归属未定 + 本人学习曲线"；⑧新增 §10-18 平台前端归属待决项（P2 前负责人三选一：招聘/后端 B 兼任/外包）；⑨§3 速度链路、§6.2 P1/P2 补"Python 原型先行/推理节点 Python 化"注记；⑩§8.5 新增"Python 切入专项资源"四条。v1.7（2026-11-24 七次修订，基于机载算力与 ROS 发行版专项核验）——①§3 OS 行拆分开发机/外挂（24.04+Jazzy）与 Go2 板载 Orin（JP5.1.1/20.04，不作 Jazzy 运行环境）；②§3 边缘 AI 补 TensorRT 以交付机 JetPack 为准、RF-DETR 仅 N–L 尺寸为 Apache-2.0；③§3 仿真补 Humble→Fortress 配套；④§4 新增"算力部署层"（六层→七层）；⑤§5 EDU 改 Nano/NX 选型并标注 44,999 待核、充电桩采购时点统一；⑥§6.2 P0 增 JetPack/TensorRT/Orin/网口实测项，P1 增算力拓扑，P2 推理改"TensorRT 服务上板"；⑦§7 注记改"按本人表态调整"并修 pluginlib 笔误；⑧§8.1/§8.2/§8.4 同步机载发行版约束；⑨修正 quadruped_ros2_control Isaac Sim 已支持（2025-05-20）；⑩robot_localization 删未核实的 3.8.4/4.0.0 版本号；⑪§9 新增风险 13、Top 12→13；⑫§10-12 增 B2 下单时点与 x86 优势，§10-17 foxglove 状态更新，新增 §10-19 机载算力方案；⑬§11 补 9 条一手来源、修正手册引用口径。v1.8（2026-11-24 八次修订，基于外部独立核查约 40 项声明，改动 19 处）——①§5 Go2 价格按 **2026-06 降价**更新（AIR 9,997→8,997、PRO 18,600→15,600），EDU 激光智能版改为 ¥69,999～79,999 区间并补同济采购预算与检索日期；②§2-1 成本口径拆分为**国网规划口径（50 万–100 万、回收期 2–3 年、年省人工 50–80 万）**与**咸亨 2026-05 专访口径（90 万–100 万均价）**，删除"30 万/100 万确为咸亨表述"，§5 市场锚点注记同步；③§5 拓展坞改"随 SKU 交付、官方手册写作可选配"（两处）；④**§5 新增"外挂算力（x86）"采购行**、§6.2 P0 采购清单补入——v1.7 引入外挂算力拓扑后该机未进预算的缺口；⑤§6.2/§5 充电桩改为"与验证机同期下单"，§10-12 B2 下单提前至 P1 中期（原 P1 末下单 + 8-12 周会使到货落在 P3 起始日）；⑥§3 导航行 Nav2 版本 1.3.13→**1.3.14** 并标注 1.3.12 的 CVE 待核；⑦§3 里程计行补 `/utlidar/robot_odom` 的 **bare-DDS（`_CREATED_BY_BARE_DDS_APP_`）**特性与空消息排查要点；⑧§3 OCR 改 **PaddleOCR 3.x** 并标注 2.x 的 PyMuPDF/pdf2docx AGPL 依赖；⑨§3 交付行 Docker 边界改为"平台端+外挂 x86 全量、Orin 仅推理容器"；⑩§9 风险 9 补 D-FINE/RT-DETR 的 Objects365 权重许可尽调项；⑪§8.3"P1 中期"改"P1 前半段"；⑫§7 增 `plan/prompt.md` 背景段未同步的显式注记；⑬§5 B2 国内价补第三方 40–68 万区间；⑭七腾"IIB T4 Gb"降级为"待厂商确认"（§5/§11）；⑮§11 咸亨条目拆分并补 2026-05 专访链接、华经金额口径归属加待回查注。v1.9（2026-11-24 九次修订，按外部复核意见修正）——①§5 Go2 价格：2026-06 降价数字保留但改注"媒体报道/淘宝客服口径"，并补官网现页仍为 AIR 9,997/PRO 18,600/X 29,999，EDU 智能版改 ¥44,999～49,999 待书面确认；②§6.2/§10-16/§11 雷达口径改为"现产 L2、2023–25 批次/英文页/旧手册 L1"；③§5/§6.2/§9 风险 11/§10-5 补自动回充 SKU 前置条件（EDU Plus + Mid-360/XT16）；④§5 载荷改为 AIR 7/10、PRO 8/10、X/EDU 8/12；⑤§5 X 充电桩改为官方规格表 ●（手动放桩），自主回充仍需 EDU Plus+LiDAR；⑥§3 Nav2 CVE 改为 ≤1.3.11、1.3.12+ 已修复；⑦§2-5/§11 华经数据窗改为 2018–2020 合计；⑧§3/§10-17 foxglove 改为 3.4.x（当前 3.4.3）；⑨§6.2 P0 交期条件化、P1 分层验收、P2 自动回充标注 SKU 依赖、P0 增现场场景筛查；⑩§7 补分工调整须负责人确认；⑪§3 交付行"Jazzy 容器"表述修正；⑫§8.5 书目表述改为"含 Nav2 内容、无独立章"；⑬§5 补桩交期/云台参数/拓展坞供电等待核标注。**说明：v1.2-v1.7 记录中出现的 robot_localization 具体版本号（3.10.0/3.8.4/4.0.0）一律作废，正文不锁定版本，以官方 CHANGELOG 实时为准；v1.3/v1.4 中关于 Go2 雷达"中文官网写 L1"与华经"2021 基期/未标注统计窗"的表述已被 v1.9 修正，v1.8 中"1.3.12 的 CVE 待核"亦以 v1.9 为准（CVE 影响 ≤1.3.11，1.3.12+ 已修复），均以正文与 v1.9 为准。**本次核查未覆盖/仍待核：B2 美国价 $94.6k 上限归属（RobotShop B2-W Nav Kit 与 RobotLAB B2 Nav Kit 两源不一）、七腾防爆证书；四足下游 74% 与应急管理部指南日期本轮已核（分别为 31.58%+42.30%≈73.88%、2022-01-29 印发/2022-02-09 公开）。*

*术语统一（2026-11-26，版本号不变）：x86 算力机全文统一称"外挂 x86 / 外挂算力"，内容无其他变化。*

*v1.10（2026-11-26 十次修订，按宇树官方文档正文复核回充与外接雷达）——①§5 验证机改为 Go2 EDU Plus、不含外接雷达、NX 拓展坞；删除"自主对接回充仅 EDU Plus+Mid-360/XT16"的口径，改为"自动回充前提是 NX 拓展坞＋充电桩（二维码回充服务），不是外接雷达"，P2 自动回充不再要求激光智能版，预算按不含雷达的 EDU Plus 计；②§5 修正拓展坞供电接口归属（12V/3A、5V/3A 为拓展坞输出，非 Go2 本体接口）；③§5 充电桩行改为随验证机采购，补海外挂牌 1,080 欧元含税；④§6.2 P0 采购项与自动回充 SKU 确认同步，到货验收增加"拓展坞 NX 版、二维码回充服务可启动"；P2 验收口径改为"Nav2 回桩＋二维码回充对接"；⑤§9 风险 11 重写（官方有现成服务，风险转为回桩定位精度与实测成功率，补兜底方案）；⑥§10-5 验证机档位定为 EDU Plus 不含雷达，X 口径改为"可手动放桩、做不到自动回充"；⑦§10-19 补"拓展坞 SDK 与系统不可改动，否则回充程序失效"；⑧新增 §10-20 回充方案定案；⑨§3 SLAM 行注明宇树 SLAM 导航服务的适用范围，本期不采用；⑩§11 回充来源换为官方三页。依据：`research/hardware/charge.md`。*

*v1.11（2026-11-26 十一次修订，按用户 6 人口径定案）——①§1 团队改为 6 人、不设专职 C++/算法，C++ 深度定制由外部顾问兜底；②§5 预算人力 7 人→6 人；③§6.2 P1 的 sport 桥接 C++ 化改为“待外部顾问到位”；④§6.2 四足注意事项与 §9 风险 5 的 2.5D 可通行性改为外部顾问承接或 P4 立项；⑤§7 标题改 6 人，主表 C++ 专职岗改为“外部顾问（不占编）”，阶段矩阵删除 C++ 列并补说明；⑥§7 注记同步：C++ 深度定制由外部顾问承接、平台前端在“后端 B 兼任/外包”二选一；⑦§8.1/§8.2/§8.4 的 C++ 兜底与协作对象统一改为外部顾问；⑧§9 风险 10 的“C++ 到岗”改为“外部顾问资源锁定”；⑨§10-18 平台前端由三选一改为二选一（不新增编制）；⑩同步 `3_question` 的 7 人人力成本与 C++ 后端表述，`2_report` 依据版本升至 v1.11。*

*v1.12（2026-11-26 十二次修订，按用户定案：研发阶段统一、删除顾问）——①§6.2 增加三阶段口径并同步表内标签：MVP 阶段 = P0+P1（跑通仿真与验证机、团队入门），功能集成 = P2（在验证机上按客户需求加拍照/识别/巡检/避障/回充），量产机改造 = P3（前半段公司内改造测试、后半段进厂调试），P4 超出本期；②删除全部外部顾问表述：§1 团队行、§5 预算科目、§6.2 P1 sport 桥接、四足注意事项（2.5D 可通行性）、§7 团队表顾问行与两条注记、§8.1/§8.2/§8.4、§9 风险 5/10/风险表；③原本由顾问承接的能力改为"本期不做"：Nav2 插件级 C++ 定制、2.5D 可通行性（楼梯）列 P4 评估、sport 桥接长期采用 Python 原型；④联动 `2_report`（阶段名、路线图、删顾问预算、6–8 个月改为"验证机 MVP"口径）、`3_question`（§5.4 阶段表、删顾问）、`4_purchase`（批次与阶段名、删顾问行）；⑤开发机口径统一为新购笔记本（`3_question` §2 Q2 与 §9 同步 `4_purchase` 方案 A，旧机升级为保底）；⑥识别推理先在外挂 x86（CPU/ONNX），板载 Orin 的 TensorRT 作为后续提速方案（§6.2 P2）；⑦B2 下单时点定为验证机 MVP 验收后（T+8），P3 周期改为 T+8~T+17（交期 8-12 周 + 装机 2-3 月 + 进厂 2-3 月），总周期 14–17 月；⑧现场机定为成套机（团队无硬件能力，集成与整机质保留在厂商侧），依据 `research/hardware/production.md`，§5 B2 行与 §6.2 P3 同步。*

*v1.13（2026-11-26 十三次修订，按采购清单复核结论同步）——①云台从 P0 采购清单移到 P2：本期只买可见光云台（T+2 询价、T+3 阶段门判断后下单、T+4 前到货），双光留二期（§4、§5 载荷行、§6.2 P0/P2、§10-6），依据 `research/hardware/visible_gimbal.md`；②§5 开发配套改为新购笔记本 ×3（旧机升级为保底，测试与研发共用设备），依据 `purchase/index.md` §2.1；③§5 外挂算力行去掉"装狗背需 IP54+"（Go2 仅用于办公区，不做防护等级要求）；④§6.2 P3 补现场云台相机与自主充电方案写进配置单、T+6 起询价；⑤同步 `2_report`（依据版本）、`3_question`（依据版本、§2.4–2.6 开发机方案、§5.2–5.5 推理位置与供电、§8.2 配置单、§8.3 数据流）、`4_purchase`。*

*v1.14（2026-11-27 十四次修订，按用户定案：团队 5 人、不设专职测试）——①§1 团队改为 5 人（研发 3 人 = 2 后端 + 1 前端，加 1 产品 + 1 负责人），不设专职测试；②§5 开发配套去掉"测试与研发共用设备"，预算框架人力由 6 人改为 5 人（预算月数未改）；③§6.2 P2 的仿真回归与 rosbag 回放体系改由研发自建；自动回充维持为 P2 退出标准（必须档，2026-11-27 用户确认）；④§7 标题改 5 人，删除测试行与阶段矩阵的测试列，测试职责并入研发自测（仿真回归与 rosbag 回放归前端，实机验收用例归后端 A），验收由产品把关；⑤§10-18 编制口径同步；⑥联动 `2_report`、`3_question`、`4_purchase`、`research/hardware/` 相关段落，以及项目配置（`AGENTS.md`、`CLAUDE.md`、`.claude/` 下规则、技能、代理与钩子）。*

*v1.15（2026-11-27 十五次修订，按用户定案：感知集成归后端 A）——①§7 阶段矩阵 P2：感知集成由前端列移到后端 A 列，前端保留 nav 跟调与仿真回归；②§7 末段 AI 视觉段落改为"感知集成节点由后端 A 承接"；③§8.1 主线第二阶段去掉感知集成并加注移交；④§8.2 第 10 项收窄为任务级编排、机器人抽象层接口、仿真回归；⑤§8.4 P2 产出去掉感知集成，补仿真回归与 rosbag 回放；⑥联动 `3_question`（§0/§6.3/§6.4/§7.5/§7.8/§9）、`research/hardware/` 的 `visible_gimbal.md` 与 `cloud_gpu.md`，`2_report` 依据版本同步（正文原已按后端 A 写）。*

*v1.18（2026-12-01 十八次修订，按用户定案：现场机改为宇树 A2 标准版，B2 成套机为备选）——①§4 架构图、§5 现场机行、充电桩行、防护条、预算框架改为 A2 口径，防护由"必须整机 IP67"改为软指标；②§6.2 工期段与 P3 行：交期改询价，T+14~T+17 注明待交期确认后复核；③§9 风险 12 重写为"现场机采购与落地"；④§10-6 待询价清单、§10-12 采购里程碑、§10-19 机载算力按 A2 改写，删除未在来源中找到的"B2-W 出厂 22.04"；⑤§11 补宇树 A2 开发指南、官网 A2 页与中关村在线出处；⑥联动同步 `plan/index_v2.md`（v2.9）、`purchase/index.md`、`research/hardware/` 与项目配置（`AGENTS.md`、`CLAUDE.md`、`CLAUDE_CONFIG_GUIDE.md`、`.claude/rules/`、技能与代理）。依据：`research/hardware/production.md`（2026-12-01）。同日结构调整：文件夹去掉数字前缀（`plan`、`purchase`、`research`、`docs`），周报与问答两个文件夹已删除；本文件历史记录里的旧文件夹名（`1_plan`、`2_report`、`3_question`、`4_purchase`、`5_research`）保持原样，仅作历史。*

*v1.17（2026-11-29 十七次修订，配置审计后的只读边界澄清）——§7 分工对照注记明确 `plan/prompt.md` 为只读原始需求，删除“下轮修订 prompt.md”的建议；不改变团队分工或技术结论；联动 `2_report`（v2.16，仅依据同步）、`3_question`（依据版本与完整路径章节引用）及项目配置。*

*v1.16（2026-11-27 十六次修订，按用户定案：三人均衡分工、统一称谓、数字表口径）——①§1 团队与分工改为研发 A、研发 B、研发 C（不区分前后端）；②§3 边缘 AI、§6.2 P2、§7 末段、§9 风险 8："数字表读数"定为数显表 OCR（必须档），指针表读数列为争取档，识别口径改为 2 项必须 + 2 项争取；③§7 分工表与阶段矩阵按均衡分工重排：sport 桥接与 twist_mux（速度链路、安全机制）、传感器接入与时间戳对齐归研发 A，CI 与回归流水线、机器人-平台接口文档与机器人侧接入客户端归研发 B，回充流程归研发 A（回桩定位精度归研发 C），三人同步补 ROS 2 基础，稳定验收期实机值守每周轮换；④§7 注记与 §10-18：平台最小页面由研发 B 兼任，分工仍待负责人书面确认；⑤§8 标题与 §8.1/§8.2/§8.4 同步（sport 桥接、时间戳对齐、CI 流水线移出本人清单，补回桩定位精度）；⑥联动 `2_report`（v2.15）、`3_question`、`4_purchase`、`research/hardware/` 与项目配置（`AGENTS.md`、`CLAUDE.md`、`.claude/` 下规则、技能、代理）。*

