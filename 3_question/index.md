# 具身智能项目 · 八个问题详细解答

> **依据**：`1_plan/prompt.md` 背景段与 `1_plan/index.md` v1.17（2026-11-29 十七次修订）。
> **原则**：能对应到 `1_plan/index.md` 的结论直接标注章节（如 §5、§8.3）；超出 `1_plan/index.md` 的工程判断标注"建议/待验证"；价格、交期、厂商政策会变，一律以实时询价与书面确认为准。
> **说明**：本文不改动 `3_question/prompt.md` 任何内容。

---

## 0. 结论速览

| # | 问题 | 结论 |
|---|---|---|
| 1 | 为什么排除 MuJoCo | 它擅长步态/RL/接触动力学研究，而本项目运动控制由宇树固件封闭完成；它没有官方 ROS 2/Nav2 集成与成熟传感器/场景生态。排除的是"作为主仿真器"，不是否定 MuJoCo 本身 |
| 2 | 用哪台电脑 | **主开发机选新购笔记本 ×3（`4_purchase/index.md` §2.1 方案 A：32GB + RTX 独显 + RJ45，约 2.6 万元）**；旧机 i5-12400 升级 32GB + SSD 作为保底方案 B。**Mac 作辅助终端**（远程 SSH、文档、React、演示）；**真正的 ROS 运行环境是 P0 采购的外挂 x86**；它上背后，仿真回归、CI、CVAT 在开发机上跑 |
| 3 | 怎么开始第一步 | 第一步不是看视频，而是：找领导书面确认三人均衡分工（你主责导航与巡检编排，见 `1_plan/index.md` §7） → 当天把 WSL2 + Ubuntu 24.04 + ROS 2 Jazzy 跑出 talker/listener → 第 1 周写出第一个 rclpy 节点。仿真先行，不等机器人 |
| 4 | 验证机为什么 P0 就买 | 验证机是"验证接口与路线的早期样机 + 开发/测试/演示平台"，不是交付机。仿真替代不了硬件接口、时间戳、DDS、雷达型号、充电桩、供电与载荷；且交期 4-6 周，晚下单就是整体顺延。正确做法是**仿真与采购并行**，不是"仿真跑通再买" |
| 5 | 外挂算力是什么 | 随机器人一起移动的外挂 x86 计算机（俗称"算力背包"）。因为 Go2 板载 Orin 出厂 Ubuntu 20.04/JetPack 5.1.1 跑不了 Jazzy，所以 Nav2/SLAM/感知集成全放它上面，**首版识别推理也在外挂 x86 上跑**（CPU/ONNX），Orin 的 TensorRT 推理作为速度不够时的后续方案。P1 起必须有，P0 与验证机同期下单 |
| 6 | 软件开发有哪些、你能接哪些 | 机器人端有 10 类模块、平台端有 10 类、工具链 5 类。你应以 Python 主责：Nav2 配置/行为树/巡检编排、任务编排、仿真与 rosbag 回归用例、Web 调试面板；sport 桥接与时间戳对齐归研发 A，CI 与回归流水线归研发 B（2026-11-27 定）；C++ 插件与底层驱动不接 |
| 7 | 个人计划 | 前 8 周按 §8.3 逐周执行（本文补到逐日）；第 3-6 个月按"实机闭环 → 调参 → 巡检编排 → MVP"推进。3-6 个月可成为 nav 应用线的核心，但"算法研究线"是 2-3 年的事，要分开看 |
| 8 | 项目闭环 | 场景需求 → 选型 → 采购验收 → 环境 bring-up → 仿真闭环 → 实机闭环 → 巡检 MVP → 试点 → 产品化。每步都有明确产出物、下游消费者、风险闸门。最终效果是"可交付、可复制、可计价的巡检业务闭环"，不是"狗会走" |

---

## 1. 为什么 MuJoCo 被排除了

### 1.1 MuJoCo 到底是什么

MuJoCo（Multi-Joint dynamics with Contact）是一个**接触动力学仿真引擎**，2021 年被 DeepMind 收购后于 2022 年以 Apache-2.0 开源。它的核心强项是：

- 接触/摩擦/关节约束的高保真、高速度求解；
- 强化学习（RL）训练，尤其是 MJX 的 GPU 并行大规模采样；
- 模型预测控制（MPC）、全身控制（WBC）、腿足步态研究；
- sim2real 策略迁移研究。

它在**学术界的腿足控制研究**里非常常见——`legubiao/quadruped_ros2_control` 这类项目同时支持 Gazebo、MuJoCo、Isaac Sim，就是因为它面向的是"控制算法研究"。

### 1.2 本项目的仿真需求是什么

本项目的目标是**工厂巡检应用集成**，不是研究步态控制。仿真要回答的问题是：

1. Nav2 的地图/代价地图/规划器/控制器参数在厂房环境里是否合理；
2. 行为树、巡检点位、回充流程的逻辑是否正确；
3. 传感器（LiDAR/相机/IMU）数据流、TF、时间戳是否对齐；
4. 回归测试能否在 CI 里 headless 跑；
5. 场景资产（厂房、货架、走廊、坡道）能否快速搭建。

### 1.3 逐项对比

| 维度 | MuJoCo | Gazebo Harmonic | 本项目权重 |
|---|---|---|---|
| 定位 | 物理引擎/控制研究 | 机器人系统仿真器 | Gazebo 胜 |
| ROS 2 集成 | 无官方桥；社区 `mujoco_ros2_control` 生态小 | **官方 `ros_gz`**，Jazzy 有二进制 | Gazebo 完胜 |
| Nav2 集成 | 无官方路径 | Nav2 教程默认仿真环境 | Gazebo 完胜 |
| 传感器模型 | LiDAR/深度相机/IMU 需自行拼 | 现成 sensor plugins、GPU 激光、相机 | Gazebo 胜 |
| 场景资产 | 少，需自建 | 社区世界/建筑编辑器/模型库 | Gazebo 胜 |
| 接触/步态保真 | **强** | 一般 | MuJoCo 胜，但本项目不用 |
| RL 大规模训练 | **强（MJX）** | 弱 | MuJoCo 胜，但本项目不用 |
| 与 Jazzy 同寿命 | 无版本绑定概念 | Harmonic 支持到 2029-05，与 Jazzy 同寿 | Gazebo 胜 |
| 团队学习成本 | 高（需控制/RL 背景） | 中（ROS 教程多） | Gazebo 胜 |

### 1.4 关键判断：为什么"步态保真"这个唯一优势用不上

Go2 的运动控制是**宇树出厂固件封闭完成的**：你通过 `/api/sport/request` 发速度/姿态指令，狗自己完成步态、平衡、地形适应。你们不自研步态、不训练 RL 策略、不做 WBC。因此 MuJoCo 最核心的价值（接触动力学 + 步态 RL）在本项目里**没有落点**。

`1_plan/index.md` §2-3 的表述是准确的：MuJoCo 的定位是"步态 RL/MPC 研究/仿真引擎"，个别四足项目同时支持它属于 sim2real/研究用途，本项目不作为主栈。

### 1.5 什么情况下才需要把 MuJoCo 加回来

以下任一条件成立时，才值得作为"第二仿真器"评估（仍不建议替换 Gazebo）：

- P4 以后要自研步态/RL 策略（例如特殊地形、摔倒恢复）；
- 要做高保真接触仿真（爬楼梯、越障、负障碍）且 Gazebo 精度不够；
- 要与高校/研究机构合作做 sim2real 策略迁移；
- 需要 MJX 做大规模并行训练。

届时它是"研究工具"，不是"交付链路"的一部分。

### 1.6 顺带说明：为什么也没选 Isaac Sim

Isaac Sim 渲染与物理更强，但：需要 RTX GPU、安装体积大、许可与部署复杂、团队没有 GPU 工作站、与 Jazzy 的版本配套更重。Gazebo Harmonic 轻量、与 Jazzy 官方配套、够用。**选型是按项目目标裁剪，不是技术排名。**

---

## 2. 两台电脑怎么选：结合配置的具体分析

### 2.1 两台机器逐项体检

#### 公司电脑

| 项目 | 配置 | 判断 |
|---|---|---|
| 系统 | Windows 10 Enterprise LTSC 2021（19044） | 支持 WSLg；但 **LTSC 2021 服务于 2027-01-12 结束**，项目 P3（2027 年）时已 EOL |
| CPU | i5-12400（6 性能核 12 线程，2.5GHz 基频/4.4GHz 睿频） | **够用**，跑 Nav2/编译没问题 |
| 内存 | 16GB DDR4-3200 | **最大短板**。WSL2 默认只分到约 8GB，Gazebo + Nav2 + RViz + VS Code 会非常紧 |
| 显卡 | Intel UHD 730（128MB 显存，共享内存） | 无 CUDA；OpenGL 能力够 RViz，但 WSL2 下 Gazebo 渲染依赖 WSLg 的 D3D12 虚拟化，**有已知崩溃/内存泄漏问题**（`1_plan/index.md` §8.3） |
| 存储 | 238GB SSD + 932GB HDD | SSD 偏小（Ubuntu+ROS+Docker 镜像很容易吃 80-120GB）；HDD 跑 colcon 编译和 Gazebo 资产**很慢**，只适合存 rosbag/数据 |
| 网络 | 板载有线网口 | **优势**：可直接接狗的 192.168.123.0/24 网段 |
| 可改造性 | 台式机，通常可加内存/加 M.2 SSD | **优势**：几百元就能补齐短板 |

#### 个人 MacBook Pro 14（2021，M1 Pro）

| 项目 | 配置 | 判断 |
|---|---|---|
| 系统 | macOS（Apple Silicon） | 不是 ROS 2 的目标平台 |
| CPU | M1 Pro（8/10 核） | 很强，编译/编辑体验好 |
| 内存 | 32GB 统一内存 | **充裕**，但帮不了 Gazebo（见下） |
| 显卡 | M1 Pro GPU（14/16 核） | 强，但**不支持 CUDA**；Docker Desktop 的 Linux 容器**没有 GPU 直通**，Gazebo 只能软件渲染（llvmpipe），基本不可用 |
| 存储 | 1TB | 充裕 |
| 架构 | **ARM64** | ROS 2 Jazzy 在 Ubuntu 24.04 arm64 有官方 deb，但 Gazebo GUI 在容器里没有 GPU；原生 macOS 的 ROS 2 只有源码编译（Tier 3），Gazebo Harmonic 在 macOS 也是源码编译且脆弱 |
| 网络 | 需 USB-C 转以太网 | 可解决，但多一个转接件 |
| 便携/演示 | 极佳 | **优势**：客户演示、移动办公、开会 |

### 2.2 关键约束：为什么 Mac 不能当主力

不是"Mac 性能不行"，而是**工具链不匹配**：

1. **部署目标是 x86_64 Ubuntu 24.04**（外挂 x86、B2 的 x86 开发机、Docker amd64 镜像）。在 ARM64 Mac 上开发，等于全程"交叉环境"，问题会被放大。
2. **Gazebo 在 Mac 上没有可用的 GPU 加速路径**：Docker Desktop 不直通 Metal；UTM/Parallels 的 Linux 3D 加速有限；原生 macOS 构建 Gazebo 是源码级折腾。Nav2 的调试高度依赖 RViz/Gazebo 可视化。
3. **ROS 2 Jazzy 官方二进制只覆盖 Ubuntu 24.04**（amd64/arm64），macOS 不在官方支持矩阵。
4. **团队协作**：同事、文档、镜像、CI 全是 Linux x86；你一个人用 macOS 会不断遇到"我这里能跑"的问题。

Mac 的正确角色是**控制终端**：

- VS Code Remote-SSH 连到公司 PC 或外挂 x86，写代码、跑终端；
- 浏览器看文档、Foxglove Web、平台前端；
- React/Node 前端开发（原生 arm64，体验最好）；
- 客户演示、移动办公。

### 2.3 公司电脑的硬伤与改造

公司 PC 的架构是对的（x86_64），短板是内存、磁盘、GPU 虚拟化。改造优先级：

| 优先级 | 改造 | 说明 | 成本量级 |
|---|---|---|---|
| P0 | **内存 16GB → 32GB** | 加一条同规格 DDR4-3200 UDIMM（先确认插槽与是否焊死；台式机通常可加）。这是 `1_plan/index.md` §5"每名开发人员 32GB"的底线 | 几百元 |
| P0 | **加 1TB NVMe SSD** | 确认主板有空余 M.2 槽；Ubuntu 装新盘，Windows 不动，最安全。也解决 WSL2 的 ext4.vhdx 占满 C 盘的问题 | 几百元 |
| P1 | WSL2 → 双系统 Ubuntu 24.04 | 性能最优、与真机一致；但需 IT 审批、BIOS、分区、BitLocker 处理 | 0 元（时间成本） |
| P2 | 独显 | 不建议给这台机器加；训练放公司 GPU 服务器/云端，端侧只推理 | — |

> 注意：如果公司电脑开了 **BitLocker**，调整分区前必须暂停/解密；双系统还要关闭 Windows"快速启动"、确认 Secure Boot（Ubuntu 官方支持 Secure Boot，可保持开启）。

### 2.4 三种可行方案（按优先级）

**方案 A（推荐，已定，见 `4_purchase/index.md` §2.1）：新购笔记本 ×3**

- 原厂 32GB / 1TB / RTX 独显（约 8,800 元/台），装 Windows + Ubuntu 24.04 双系统，MVP 阶段起以 Ubuntu 为主力；
- P0 尽早下单外挂 x86（本来就是 `1_plan/index.md` §5 的采购项），到货后放办公室，装 Ubuntu 24.04 + Jazzy + Gazebo，开 SSH，兼作共享仿真与 CI 主机；
- 你用 Mac 或开发机通过 VS Code Remote-SSH 连它，重活全在 x86 上跑；
- 机器人到货后，这台机器再背到狗上；仿真回归、CI、CVAT 转到开发机上跑。**一台机器，先当开发服务器，后当机载算力，不浪费。**

**方案 B（保底）：现有开发机升级**

- 每台加 16GB 内存 + 1TB SSD（千元级/台，先确认插槽与 M.2 空位），装 WSL2（先）→ 双系统（后），内存必须到 32GB；
- Gazebo 用 headless（`gz sim -s`）+ RViz 可视化，减少 GUI 崩溃；双系统 Ubuntu 24.04 作为 P1 后的主力；
- 缺点：核显跑仿真偏吃力，台式机不便带到机器人旁联调。

**方案 C：Mac 主力（不推荐）**

- 只有在"公司 PC 完全不能用/不给管理员权限"时才考虑；
- 做法：Mac 上只做编辑 + 远程 SSH 到一台 Linux x86（外挂 x86 或公司服务器），**不在 Mac 本地跑 Gazebo/Nav2**；
- 不要试图在 Mac 上源码编译整套 ROS 2 + Gazebo，投入产出比极低。

### 2.5 如果只能选一台

**选 x86 开发机（新购笔记本，或升级后的公司 PC）。** 理由排序：

1. x86_64 与部署环境一致（这是决定性的）；
2. 可以装 Ubuntu 24.04 双系统，获得与真机一致的环境；
3. 有有线网口，直接接狗；
4. 是公司资产，长期放在工位、接公司网络、装公司软件都合规；
5. Mac 的 32GB 内存优势，在"远程开发"模式下可以由外挂 x86 替代。

但必须接受一个前提：**内存不到 32GB，体验会很差**。如果新机和升级申请都被拒，就把方案改成"公司 PC 只做轻量客户端 + 外挂 x86 做全部重活"，此时 Mac 反而是更好的客户端（32GB 跑 VS Code/浏览器更从容）。

### 2.6 一张表说清分工

| 用途 | x86 开发机 | MacBook Pro | 外挂 x86 |
|---|---|---|---|
| 文档/代码编辑 | ✅ | ✅（首选） | — |
| ROS 2 / Nav2 运行 | ✅（WSL2/双系统） | ❌（不本地跑） | ✅（**唯一主力**） |
| Gazebo 仿真 | ✅（方案 A 独显，双系统）/ ⚠️（方案 B 核显，WSL2 有坑，建议 headless） | ❌ | ✅ |
| RViz/Foxglove | ✅ | ✅（远程/Web） | ✅ |
| 接狗有线网络 | ✅ | ⚠️（需转接） | ✅（双网口） |
| React/Web 面板 | ✅ | ✅（首选） | — |
| 客户演示 | ✅（笔记本）/ ⚠️（台式） | ✅ | — |
| 模型推理 | ❌ | ❌ | ✅（CPU/ONNX；TensorRT 在板载 Orin，作后续提速） |
| 模型训练 | ⚠️（方案 A 独显可做小模型试错） | ❌ | ❌（用云 GPU） |

---

## 3. 选定电脑后，具体怎么开始

### 3.1 先纠正一个常见误区

**第一步不是"学完 ROS 2 再开始"，也不是"等机器人到货"。** 第一步是两件事同时做：

1. **组织动作**：找领导把"你主责 nav 应用线、Web 只做调试面板"这件事**书面确认**（会议纪要/邮件）。`1_plan/index.md` §7 明确写了：现行分工（2026-11-27 定，三人按主线均衡：研发 A 机载集成、研发 B 平台与工具链、研发 C 导航与巡检编排）**必须由负责人书面确认**。不确认，你后面会被平台页面和 nav 两头拉扯。
2. **技术动作**：当天把环境跑起来，拿到第一个"可复现的最小闭环"。

### 3.2 今天就能做的 3 件事（约 2-3 小时）

1. **确认资源**：向领导提三件事——(a) 分工书面确认；(b) 公司 PC 加 16GB 内存 + 1TB SSD 的预算（引用 `1_plan/index.md` §5"32GB 内存为推荐配置"）；(c) 外挂 x86 的采购规格与下单时间（引用 `1_plan/index.md` §5 新增行与 §10-19）。
2. **建仓库**：公司 GitLab 建 `nav-lab`，目录先定：
   ```
   nav-lab/
     docs/        # 环境、问题、周报
     src/         # ROS 2 包
     sim/         # Gazebo world / 场景脚本
     web/         # 调试面板
     scripts/     # 工具脚本
   ```
3. **建 wiki 首页**：三栏——"本周目标 / 已跑通 / 卡住的问题"。每周更新，这是你 3 个月后写述职和 runbook 的素材。

### 3.3 第 1 周逐日清单（公司 PC + WSL2）

> 前提：确认 CPU 虚拟化已开启（任务管理器 → 性能 → CPU → "虚拟化：已启用"）。若关闭，需进 BIOS 打开 VT-x。

**Day 1：装 WSL2 + Ubuntu 24.04**

管理员 PowerShell：

```powershell
# 若 wsl 命令可用
wsl --install -d Ubuntu-24.04
wsl --set-default-version 2

# 若 LTSC 没有 Microsoft Store 导致失败，用 Web 下载方式
wsl --install -d Ubuntu-24.04 --web-download

# 仍失败则手动：
# 1) 启用功能
dism.exe /online /enable-feature /featurename:Microsoft-Windows-Subsystem-Linux /all /norestart
dism.exe /online /enable-feature /featurename:VirtualMachinePlatform /all /norestart
# 2) 重启
# 3) 安装 WSL2 内核更新 MSI（微软 GitHub releases）
# 4) 安装 Ubuntu 24.04 appx
```

装完后在 `C:\Users\wangbo\.wslconfig` 写（16GB 机器先这样，升 32GB 后改成 20GB）：

```ini
[wsl2]
memory=10GB
processors=6
swap=8GB
```

> WSL2 的虚拟磁盘默认在 C 盘（238GB SSD），装 ROS + Gazebo + Docker 后可能吃紧。要么加 SSD 后把发行版迁过去（`wsl --export` / `wsl --import`），要么定期 `docker system prune`。

**Day 2：装 ROS 2 Jazzy**

```bash
sudo apt update && sudo apt install -y locales curl software-properties-common
sudo locale-gen en_US en_US.UTF-8
sudo update-locale LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8
sudo add-apt-repository universe

# 官方 ros2-apt-source（以 docs.ros.org/en/jazzy/Installation 实时页面为准）
export ROS_APT_SOURCE_VERSION=$(curl -s https://api.github.com/repos/ros-infrastructure/ros-apt-source/releases/latest | grep -F "tag_name" | awk -F\" '{print $4}')
curl -L -o /tmp/ros2-apt-source.deb "https://github.com/ros-infrastructure/ros-apt-source/releases/download/${ROS_APT_SOURCE_VERSION}/ros2-apt-source_${ROS_APT_SOURCE_VERSION}.$(. /etc/os-release && echo $VERSION_CODENAME)_all.deb"
sudo dpkg -i /tmp/ros2-apt-source.deb

sudo apt update
sudo apt install -y ros-jazzy-desktop ros-dev-tools
echo "source /opt/ros/jazzy/setup.bash" >> ~/.bashrc
source ~/.bashrc
```

验证：

```bash
ros2 run demo_nodes_cpp talker      # 终端 1
ros2 run demo_nodes_py listener     # 终端 2
ros2 run turtlesim turtlesim_node   # 终端 3（WSLg 弹窗）
```

**Day 3：装 Gazebo Harmonic 并跑通**

```bash
sudo apt install -y ros-jazzy-ros-gz
gz sim shapes.sdf        # 图形界面
gz sim -s shapes.sdf     # headless（WSL2 崩溃时的替代）
```

> WSLg 下 Gazebo GUI 有已知的上游崩溃/内存泄漏（`1_plan/index.md` §8.3 引用 gz-sim #2873）。**日常用 headless + RViz**，不要在这上面死磕。

**Day 4：写第一个 rclpy 包**

```bash
cd ~/nav-lab/src
ros2 pkg create --build-type ament_python nav_lab --dependencies rclpy std_msgs geometry_msgs
# 写 publisher / subscriber，colcon build
cd ~/nav-lab && colcon build --symlink-install
source install/setup.bash
```

**Day 5：service + action + QoS**

- 写一个自定义 `.srv`；
- 用 `ros2 service call` 调通；
- 用 `ros2 topic info -v` 观察 QoS；
- 理解"为什么传感器要用 best_effort"。

**Day 6：launch + 参数 + tf2**

- 写 `.launch.py`，用 `DeclareLaunchArgument`；
- 跑 tf2 官方静态/动态变换教程；
- 在 RViz 里看到 base_link → laser 的 TF。

**Day 7：复盘**

- wiki 写三页：环境搭建、ROS 2 核心概念、本周踩坑；
- 录一段 1 分钟 demo（talker/listener + turtlesim）。

### 3.4 前 8 周路线（对齐 `1_plan/index.md` §8.3）

| 周 | 目标 | 产出物 |
|---|---|---|
| 1 | WSL2 + Jazzy + turtlesim；node/topic/service/action | 环境 wiki |
| 2 | 第一个 rclpy 包（pub/sub/srv/action） | 通过 colcon 的 Python 包 |
| 3 | launch/tf2/URDF；并行启动 Web 副线：rosbridge + React 订阅 `/map`、位姿、速度 | "网页看狗 v0" |
| 4 | Gazebo 差速小车 + RViz2 闭环 | 仿真演示 |
| 5-6 | Nav2 Quickstart → TB3 建图 + 单点导航；网页下发 goal | 仿真导航 + Web 控狗 |
| 7-8 | Simple Commander（官方 `demo_inspection.py`）；航点面板 `followWaypoints` | 巡检航点面板 v0 |

**穿插 3 个半天专项**（`1_plan/index.md` §8.3 已列，别漏）：

1. `rosbag2` 录制/回放分析；
2. DDS/RMW 调试（`ros2 topic hz/info`、`ros2 doctor`、`ros2 daemon`）；
3. 相机-云台标定概念（内参/外参/手眼）。

### 3.5 现在不要做的事

- ❌ 不要先系统啃《机器人学导论》或 C++ Primer——会用 Nav2 之后再回头补理论，效率高得多；
- ❌ 不要一开始折腾双系统/黑苹果/源码编译 Gazebo——先用 WSL2 拿到闭环；
- ❌ 不要连看三天视频不动手——每周必须有一个可运行产物；
- ❌ 不要等机器人到货——仿真先行的目的就是让到货后的时间花在"接口适配"而不是"学概念"；
- ❌ 不要接平台大屏/数字孪生的主责——平台最小页面归研发 B（§10-18），接了会把你的 nav 主线拖死。

---

## 4. 验证机为什么在开始阶段就采购

### 4.1 验证机是什么、不是什么

**是什么**：一台早期采购的 Go2 EDU，用来**验证技术路线、接口、供应链与集成路径**，同时充当团队的开发机、测试机、演示机。

**不是什么**：不是最终交付给客户的机器。量产机改造阶段（P3）进真实工厂现场要用 **B2（IP67）**，因为宇树官方手册明确写 Go2 **不防水、不防尘**（`1_plan/index.md` §5、§9-12）。

### 4.2 仿真替代不了什么（这是核心）

| 仿真能验证 | 仿真验证不了 |
|---|---|
| Nav2 参数、代价地图、规划器/控制器逻辑 | 真实话题名、消息类型、QoS、发布频率 |
| 行为树、巡检点位、回充流程逻辑 | `/utlidar/robot_odom` 是否存在、是否 0 消息、是否 150Hz |
| TF 树结构、URDF 模型 | 传感器**时间戳对齐**（Go2+Nav2 第一坑，`1_plan/index.md` §9-2） |
| 简单场景的避障 | 金属厂房激光反光造成的幻影障碍（`1_plan/index.md` §9-4） |
| CI 回归 | DDS/RMW 实际拓扑、CycloneDDS 与 unitree_sdk2 的冲突 |
| 算法原型 | 雷达型号（L1/L2）与真实帧率、点频 |
| 任务编排 | sport API 的真实语义、站立/趴下/急停状态机 |
| — | 拓展坞供电/网口、充电桩协议、载荷安装、续航、发热、WiFi 漫游 |
| — | 二开权限、SDK/固件版本、保修条款 |

`1_plan/index.md` §9 的 13 条风险里，至少 7 条是**只有真机能暴露**的。仿真跑得再顺，也不能证明"宇树这版固件会发这个 odom 话题"。

### 4.3 "先仿真跑通，再直接接真机"行不行？

**方向对，顺序要改。** 正确做法是：

- **仿真与采购并行**：下单当天就开始仿真，不等货；
- 仿真阶段把 Nav2/BT/巡点逻辑跑通（这部分不依赖真机）；
- 真机到货后，只做"接口适配 + 调参 + 问题定位"，把不确定性集中在前 2-4 周消化。

"先仿真、跑通后再买"的问题在于：

1. **交期 4-6 周**（`1_plan/index.md` §5，渠道经验值）。你仿真跑通再下单，整体至少顺延 1.5 个月，P1 直接压到 P2。
2. **仿真跑通的标志本身依赖真机**：你无法在仿真里确认"真机的 odom 话题、时间戳、DDS 配置"，所以"跑通"是个伪终点。
3. **团队零基础**：第一次接触真机的 bring-up（遥操作、建图、定位、排障）本身要 2-4 周。放在 P1 是缓冲，放在 P2 就是事故。
4. **感知数据闭环需要真机**：检测/OCR 的数据采集、标定、sim2real 校准，仿真数据替代不了现场光照与金属反光。
5. **商务需要样机**：产品/领导见客户、做 POC，不能只带笔记本放视频。

### 4.4 成本与时序的权衡

- Go2 EDU 智能版渠道价约 ¥44,999–49,999；要 P2 自动回充，需 EDU Plus（NX 拓展坞，价格未公开、采购清单按 5–6 万估）＋充电桩，**不必买外接雷达**——官方二维码回充服务只用前置相机，不需要雷达（`1_plan/index.md` §5、`5_research/hardware/charge.md`，均需书面询价）。
- 对比：整体延期 1-2 个月的 5 人人力成本，远高于样机价格。**验证机是"用几万元买 1-2 个月确定性"**。
- 如果预算实在紧张，替代顺序是：① 租/借样机（宇树渠道、集成商、高校合作）；② 先买外挂 x86 + 仿真，真机推迟到 P1 初（接受 P1 顺延 4-6 周）；③ **不要**为了省钱买 X——X 无 Orin、无深度相机、无足端力、二开半支持，P2 会返工（`1_plan/index.md` §5、§10-5）。

### 4.5 结论

**验证机必须 P0 采购，且与外挂 x86 同期下单。** 理由一句话：它是把"未知的未知"变成"已知的未知"的最便宜手段；而且它站在关键路径上，晚买不是省钱，是把风险挪到后面。

---

## 5. 外挂算力是什么

### 5.1 词义

"外挂算力"在 `1_plan/index.md` 中指**随机器人一起移动的外挂 x86 计算机**（§5 新增行、§4 算力部署层、§10-19）——相当于给狗背一个"算力背包"。行业里也叫"背负式计算单元/边缘计算盒"：计算单元跟着本体走，而不是放在地面站。

> 注意：它不是云端算力，而是一个装在机器人身上、跑 Ubuntu 的 x86 小主机。

### 5.2 为什么必须有：一个硬约束

Go2 EDU 板载 Orin 出厂是 **JetPack 5.1.1 / Ubuntu 20.04**（ROS 2 Foxy 时代）：

- ROS 2 Jazzy 官方二进制**只支持 Ubuntu 24.04**（22.04 需源码编或容器）；
- 宇树官方**不支持**自刷 Jetson；社区可刷 JP6.2.2（22.04）/JP7.2（24.04），但非官方，有热/功耗/保修风险（`1_plan/index.md` §10-19）；
- Orin 的 CPU 与散热也不适合长期跑 Nav2 + SLAM + 点云处理。

所以方案是：**Jazzy 全栈和首版识别推理（CPU/ONNX）都跑在外挂 x86 上；本体 Orin 本期不跑我们的软件栈**，只预留 TensorRT 推理服务（HTTP/gRPC/ZMQ）作速度不够时的提速方案（拓展坞 Orin 另跑厂商二维码回充服务），ROS 2 集成节点始终留在 x86 侧（`1_plan/index.md` §3 交付行、§6.2 P2、§10-19）。

### 5.3 它跑什么、不跑什么

| 跑在外挂 x86 | 跑在 Orin | 跑在狗固件 |
|---|---|---|
| Ubuntu 24.04 + ROS 2 Jazzy | 拓展坞 Orin：厂商二维码回充服务（预编译，不改 SDK） | 步态/平衡/运动控制 |
| Nav2（planner/controller/BT） | 本体 Orin：本期不跑我们的软件；首版推理不够快时再迁 TensorRT 推理服务 | sport API 执行 |
| 检测/OCR 首版推理（ONNX Runtime，CPU） | — | — |
| slam_toolbox / 定位 | — | 传感器驱动底层 |
| 点云处理、TF、时间同步 | — | 电池/充电管理 |
| 任务编排（Simple Commander/py_trees） | — | 急停/安全 |
| rosbag2、看门狗、健康监控 | — | — |
| DDS 桥接、Web 桥接 | — | — |

### 5.4 什么阶段用

| 阶段 | 用途 |
|---|---|
| P0（MVP 阶段） | 如果先到货，**当团队共享开发/仿真服务器**（SSH/VNC），开发机当客户端 |
| P1（MVP 阶段） | **必须上机**：跑 Jazzy、Nav2、SLAM、遥操作与建图 |
| P2（功能集成） | 跑感知集成节点（含首版推理，CPU/ONNX）、巡检编排、自动回充流程 |
| P3（量产机改造） | 若换 B2，B2 自带 x86 i7 开发机（`1_plan/index.md` §10-12），可减配或继续外挂做统一 |
| P4（超出本期） | 可产品化为标准"算力背包"SKU |

### 5.5 选型建议（`1_plan/index.md` §5 规格 + 工程补充）

`1_plan/index.md` §5 给的底线：**≥8 核、≥32GB 内存、≥1TB SSD、双千兆网口（一路独立接狗 192.168.123.0/24）、12V/24V 宽压或独立电池；装狗背需减振（Go2 仅用于办公区，不做防护等级要求）。**

工程上还要注意四点（这些是 plan 没展开、但采购会踩的坑）：

1. **供电**：Go2 拓展坞对外是 12V/3A + 5V/3A（合计约 51W），带不动迷你主机。采购清单现按 100W PD 充电宝 ×2 计（`4_purchase/index.md` §2.3，每只约 1.5–2 小时）；拓展坞 XT30 口另有一路 16–45V 对外供电（官方《附加设备》接口表，给机械臂供电那一路），电流能力待厂商确认，可行则从狗体取电。电池重量要计入载荷（Go2 EDU 载荷约 8kg，极限 12kg）。
2. **散热与振动**：优先主动散热；SSD 而非 HDD；支架加减振垫。
3. **网络**：双网口是硬要求——一路接狗的内网，一路接厂区 LAN/WiFi6；不要用 USB 网卡凑合。
4. **形态**：迷你主机（NUC/工控机）约 0.5-1.5kg；若选工控机无风扇型号，注意降频。

### 5.6 常见误区

- ❌ "Orin 不是有 GPU 吗，为什么不用它跑 Nav2？"——不是算力问题，是**发行版不匹配**（20.04 跑不了 Jazzy），且官方不支持刷机。
- ❌ "放地面站行不行？"——Nav2/建图需要低延迟、断网自治；WiFi 抖动会直接毁掉定位与避障。
- ❌ "买台游戏本背着行不行？"——重量、供电、散热、固定都不现实；且游戏本续航撑不住。
- ❌ "等 P1 再买"——P1 就没有 Jazzy 运行环境，整个实机闭环无法开始。

---

## 6. 软件开发到底有哪些，你能接哪些

### 6.1 软件全景（按层拆模块）

#### A. 机器人端

| # | 模块 | 内容 | 主要语言 |
|---|---|---|---|
| A1 | 传感器接入与桥接 | LiDAR/相机/IMU/odom 驱动、点云转换、QoS、时间同步 | C++/Python |
| A2 | 运动接口桥接 | `/cmd_vel` → `/api/sport/request`；站立/趴下/急停状态机 | Python 原型 → C++ |
| A3 | SLAM/定位 | slam_toolbox 建图/localization、地图保存、重定位 | 配置 + C++ 核心 |
| A4 | Nav2 配置与调参 | costmap、planner（Smac）、controller（MPPI/RPP）、恢复行为 | YAML/XML |
| A5 | 巡检任务编排 | 点位/路线、到点动作、停留、识别触发、异常处理 | Python（Simple Commander/py_trees） |
| A6 | 感知集成 | 检测/OCR 推理服务、后处理、表盘几何解算、标定 | Python |
| A7 | 边缘自治与健康监控 | 看门狗、断网自治、diagnostics、异常 rosbag 触发 | Python |
| A8 | 自动回充流程 | 找桩、对接、充电状态、失败恢复 | Python + 厂商 API |
| A9 | 数据记录与回放 | rosbag2 策略、上传、数据集工具 | Python |
| A10 | 仿真资产与场景 | Gazebo world/SDF、spawn 脚本、场景库、headless 回归 | Python/XML |

#### B. 平台端

| # | 模块 | 内容 |
|---|---|---|
| B1 | 设备/地图/点位/路线管理 | 机器人台账、地图版本、点位 CRUD |
| B2 | 任务调度 | 例行/专项/定时/遥控接管、任务队列、多机 |
| B3 | 告警-缺陷-工单闭环 | 告警规则、分级、派单、闭环、通知 |
| B4 | 数据接入 | MQTT/WebSocket/ROS 桥、时序库、对象存储 |
| B5 | 报表与巡检报告 | 趋势、PDF/Excel、客户模板 |
| B6 | 3D 可视化/大屏/数字孪生 | Three.js/urdf-loader |
| B7 | 视频监控 | WebRTC/RTSP/GB28181 |
| B8 | MES/DCS 对接 | OPC UA/Modbus TCP/Profinet |
| B9 | 权限/审计/等保 | 多角色、操作日志 |
| B10 | OTA/远程运维 | 升级、回滚、日志、远程诊断 |

#### C. 工具链

| # | 模块 | 内容 |
|---|---|---|
| C1 | CI | colcon build/test、ament_lint、headless Gazebo 回归、rosbag 回放 |
| C2 | 容器与部署 | Docker 镜像、compose、现场部署脚本 |
| C3 | 调试工具 | RViz 配置、Foxglove layout、Groot2 行为树 |
| C4 | 数据闭环 | 采集、标注、训练、评测脚本与指标 |
| C5 | 仿真回归 | 场景用例、断言、报告 |

### 6.2 Python 可行性矩阵

| 模块 | Python 可做性 | 说明 |
|---|---|---|
| A4 Nav2 配置 | ★★★★★ | YAML + BT XML + launch，几乎无代码 |
| A5 巡检编排 | ★★★★★ | `nav2_simple_commander` 官方 Python API；`followWaypoints`/`goToPose`/`goThroughPoses` |
| A5 任务级行为树 | ★★★★★ | `py_trees`/`py_trees_ros` 纯 Python，Jazzy 有 deb |
| A6 感知集成 | ★★★★★ | TensorRT Python 绑定 + OpenCV/numpy；推理服务可 Python |
| A7 边缘自治 | ★★★★★ | rclpy 节点、diagnostics、看门狗 |
| A9 数据记录 | ★★★★★ | rosbag2 Python API、分析脚本 |
| A10 仿真场景 | ★★★★★ | SDF/XML + Python spawn/断言 |
| C1-C5 工具链 | ★★★★★ | pytest、colcon、Docker、训练脚本 |
| A2 sport 桥接 | ★★★★☆ | `unitree_sdk2_python` 可先做原型；C++ 化不在本期（性能/可靠性优化项） |
| A1 传感器接入 | ★★★☆☆ | 上层桥接/转换可 Python；驱动底层多为 C++ |
| A3 SLAM/定位 | ★★☆☆☆ | 配置与 launch 可 Python；算法核心是 C++ |
| A8 自动回充 | ★★★★☆ | 流程状态机 Python；桩的底层协议可能 C++/厂商 SDK |
| B4 数据接入 | ★★★★☆ | 若后端选 Python（FastAPI），可做；否则只做协议对接 |
| B5 报表 | ★★★★☆ | Python 生成 PDF/Excel 很成熟 |
| B6 3D/大屏 | ★★☆☆☆ | 前端是 JS/Three.js；你只做调试面板 |
| B8 MES 对接 | ★★★☆☆ | 取决于公司后端栈（Java/.NET 则不是你的） |
| Nav2 插件 | ★☆☆☆☆ | **必须 C++**（pluginlib） |
| BT 自定义节点 | ★☆☆☆☆ | **必须 C++**（BehaviorTree.CPP） |
| 实时控制/驱动 | ☆☆☆☆☆ | C++/嵌入式 |

### 6.3 你应当主责 / 参与 / 不碰

**主责（P0-P2，这是你的立足点）**

1. **A4 Nav2 配置与调参**：从仿真到实机的参数基线、costmap、恢复行为、BT XML；
2. **A5 巡检编排**：Simple Commander + 航点/动作序列；后期升级 py_trees_ros；
3. **回桩定位精度**：用 Nav2 把狗带到桩前固定点（正对二维码、距离不超过 1.5 米）；对接状态机由研发 A 做（2026-11-27 起）；
4. **A7 边缘自治基础**：看门狗、diagnostics、异常 rosbag；
5. **A9/A10/C2/C3/C5**：数据记录、仿真资产与场景、容器与部署、调试工具、仿真回归用例；CI 与回归流水线（C1）由研发 B 维护，你写用例；
6. **Web 调试面板**（副线，仅"网页看狗 + goal 下发 + 位姿/地图/遥测"）。

**P2 起扩展（你的第二增长曲线）**

7. **机器人抽象层接口定义**：ROS 2 msg/srv + Python adapter，为将来云深处等本体预留；
8. **巡检任务 DSL**：定义 YAML/JSON 任务 schema（点位、动作、识别项、停留、告警规则），Python 解析执行——这是"产品化"的关键抽象，价值很高；
9. **B4 数据接入的联调支持**（机器人-平台接口文档与机器人侧接入客户端由研发 B 主责，你参与联调，不抢平台主责）。

**参与但不主责**

- A1/A2/A3：提需求、联调、验收、排障，不写驱动/SLAM；速度链路（twist_mux + sport 桥接）、传感器接入与时间戳对齐由研发 A 主责（2026-11-27 起）；
- B1-B3/B5：提供机器人侧数据模型与接口，平台由研发 B 主责；
- B6/B7：只做调试面板与关键组件支持；平台最小页面归研发 B（§10-18，待负责人书面确认）。

**不碰**

- Nav2 C++ 插件、BehaviorTree.CPP 自定义节点（本期不做）；
- 实时控制、电机/电控、嵌入式底层；
- TensorRT C++ 极致优化；
- 平台核心后端与平台前端全量。

### 6.4 3-6 个月成为"核心骨干"的可行性评估

先把"核心骨干"定义清楚：**不是职级，而是"这条线离了你会停"**——你能独立交付 nav 应用层、能定位大部分集成问题、能写 runbook、能给别人讲清楚架构。

**可行，但有条件：**

| 条件 | 说明 |
|---|---|
| 全职投入项目 | 每周 ≥25h 在项目上，学习另算 |
| 机器人按期到货 | 交期延迟会直接压缩 P1 |
| 不被平台前端拉走 | 这是最大风险（§9-10、§10-18） |
| 场景以平层为主 | 含楼梯会引入 2.5D 可通行性，超出 6 个月范围 |

**分阶段定义：**

- **90 天**：仿真建图 + 单点导航 + 航点巡检 demo；能解释 Nav2 各组件与 TF/costmap；能定位 80% 常见集成问题；Web 调试面板 v1；团队内 1 次技术分享。
- **180 天**：实机建图/定位/导航稳定；多点巡逻与巡检编排稳定；输出调参手册与现场 runbook；能定义实机验收用例；能独立对接宇树技术支持；成为 nav 线事实负责人。

**必须诚实的一点**：3-6 个月能成为"**应用与集成**的核心"，但成不了"**算法研究**的核心"。Nav2 源码精读、自研插件、SLAM/规划算法创新，是 P3-P4（12 个月以后）甚至 2-3 年的事。把这两个目标分开，你的焦虑会少很多。

### 6.5 你的差异化价值（前端背景不是包袱）

- **可视化与调试体验**：Foxglove/RViz/自研 Web 面板，你能做得比纯后端好；
- **平台化思维**：企业级管理系统出身，懂权限、审计、工单、报表、多租户——这是机器人厂商的普遍短板，也是公司的主场（`1_plan/index.md` §2-4）；
- **任务 DSL 与数据模型**：把巡检业务抽象成配置，而不是硬编码——这需要产品/平台思维；
- **跨端联调**：WebSocket/WebRTC/HTTP/gRPC 你都熟，机器人-平台-前端全链路你能打通。

---

## 7. 个人开发计划 + 学习计划（可直接执行）

### 7.1 目标与假设

- **总目标**：6 个月内成为团队 nav 应用线负责人；12 个月内具备 Nav2 源码/插件级能力。
- **时间投入**：工作日 2h × 5 + 周末 6h + 4h ≈ **20h/周**（项目时间另算；若公司允许工作时间学习，把学习嵌进任务）。
- **学习配比**：60% 动手、25% 官方文档、10% 视频、5% 社区问答。
- **铁律**：每周一个可运行产物 + 一篇 wiki；卡住 2 小时就换路径（查文档/问人/简化问题），不硬耗。

### 7.2 第 0-2 周：逐日（第 1 周见 §3.3，这里补第 2 周）

| 天 | 任务 | 验收 |
|---|---|---|
| D8 | 自定义 msg/srv/action 包；`ros2 interface show` | 三个接口都能编译、调用 |
| D9 | QoS 实验：reliable vs best_effort；`ros2 topic info -v` | 能解释传感器为什么用 best_effort |
| D10 | launch 进阶：参数、命名空间、`IncludeLaunchDescription` | 一条 launch 起 3 个节点 |
| D11 | tf2：静态/动态广播、`tf2_ros` Python API | RViz 看到完整 TF 树 |
| D12 | URDF 基础：link/joint、`robot_state_publisher`、`joint_state_publisher_gui` | RViz 显示一个两轮车模型 |
| D13 | 把上述包整理成 `nav_lab` 仓库；写 README | 别人能按 README 复现 |
| D14 | 复盘 + 下周计划；录 demo | wiki 三页 |

### 7.3 第 3-8 周（对齐 `1_plan/index.md` §8.3）

| 周 | 学习 | 产出 | 自测 |
|---|---|---|---|
| 3 | rosbridge/roslibjs；React + WebSocket | 网页看狗 v0：显示 `/map`、`/odom`、`/cmd_vel` | 浏览器能看到地图与位姿实时变化 |
| 4 | Gazebo Harmonic：world/SDF、传感器插件、`ros_gz_bridge` | 差速小车仿真 + RViz | 能在仿真里键盘遥控 |
| 5 | Nav2 Quickstart；costmap 三层；AMCL | TB3 建图（slam_toolbox） | 建出一张可用的地图 |
| 6 | Nav2 单点导航；行为树概念 | 仿真里点哪走哪；网页下发 goal | 能解释 planner/controller/recovery |
| 7 | Simple Commander；`followWaypoints` | 3-5 个航点巡检 demo | 能跑完一圈并回到起点 |
| 8 | 参数调优初探；Groot2 | 调参记录 v1；航点面板 v0 | 能说清每个参数改了会怎样 |

### 7.4 第 3 个月（P1：实机闭环）

| 周 | 任务 | 产出 |
|---|---|---|
| 9 | 参与实机 bring-up（研发 A 主责）：网络、DDS、遥操作、`ros2 topic list/hz` | bring-up 记录（话题/频率/QoS） |
| 10 | 建图：slam_toolbox + 实机 LiDAR（时间戳对齐由研发 A 主责，你参与排障） | 办公室地图 v1；时间戳问题清单 |
| 11 | 定位 + 单点导航（研发 A 交付时间戳对齐与速度链路后进入） | 实机单点导航 demo |
| 12 | 回充点导航（到桩旁）；问题复盘 | P1 验收材料；调参日志 v1 |

**关键排障技能（必须掌握）：**

- 狗不动：`/cmd_vel` 有没有？twist_mux 放行了吗？sport 桥接发了吗？狗在站立模式吗？急停按了吗？
- 地图漂移：时间戳、odom、雷达帧率、环境特征、TF 是否断裂？
- DDS 看不到话题：domain id、网卡绑定、`CYCLONEDDS_URI`、`ros2 daemon stop`、防火墙。

### 7.5 第 4-6 个月（P2：MVP）

| 周 | 任务 | 产出 |
|---|---|---|
| 13-14 | Nav2 深度调参：inflation、robot_radius、controller 频率、goal tolerance、恢复行为 | 调参手册 v1 |
| 15-16 | BT XML 定制；异常恢复；多航点任务 | 稳定巡检路线（办公室） |
| 17-18 | 识别结果接入巡检编排（与研发 A 联调感知集成的上报接口）；到点触发拍摄 | 识别-编排联调通过 |
| 19-20 | 回归用例：仿真回归 + rosbag 回放用例、仿真障碍场景用例（自测；实机障碍场景用例归研发 A，CI 与回归流水线归研发 B） | 回归用例集 v1 |
| 21-22 | 任务编排（py_trees_ros）；任务 DSL；告警上报 | 巡检 MVP 联调 |
| 23-24 | 回桩定位精度（回充流程由研发 A 主责）；平台对接联调（机器人侧接入客户端由研发 B 主责）；runbook | P2 验收 + 现场手册 |

> 感知集成（原 17–20 周的内容）自 2026-11-27 起由研发 A 主责，本人不做；回充流程同归研发 A；sport 桥接、时间戳对齐、CI 与回归流水线不在本人清单。分工见 `1_plan/index.md` §7。

### 7.6 每周固定节奏

| 时间 | 内容 |
|---|---|
| 周一 30min | 定本周 1 个主目标 + 1 个学习主题 |
| 周二-周四 2h/天 | 深度动手（关掉 IM，只做一件事） |
| 周五 1h | 复盘：写 wiki、整理问题、更新看板 |
| 周六 5h | 项目推进（仿真/实机/联调） |
| 周日 3h | 学习（文档/源码/论文）+ 1h 下周计划 |

### 7.7 学习资源与用法

**官方（第一优先）**

- ROS 2 Jazzy 教程：`docs.ros.org/en/jazzy/Tutorials.html`（Beginner CLI → Client libraries → Intermediate）
- Nav2：`docs.nav2.org`（Getting Started → Navigation Concepts → Configuration → Tuning → Simple Commander → BT XML；引用带 `/jazzy/` 版本段）
- Gazebo：`gazebosim.org`（ros_installation 配套表）
- Unitree：`github.com/unitreerobotics/unitree_ros2`、`unitree_sdk2_python`

**进阶**

- Articulated Robotics "Build a Mobile Robot"（已适配 Jazzy + Harmonic）
- 《A Concise Introduction to Robot Programming with ROS 2》2nd ed（Ubuntu 24.04 + Jazzy）
- Nav2 源码：`nav2_simple_commander`、`nav2_bringup/params`、`slam_toolbox` 配置
- ROSCon 演讲：MPPI、Smac、Nav2 架构

**中文**

- 鱼香 ROS 论坛（活跃，注意 Humble/Jazzy 版本差异）
- 古月居（基础概念）
- 赵虚左《ROS2 理论与实践》（B 站）

**代码阅读清单（按顺序）**

1. `nav2_simple_commander` 的 `BasicNavigator`（理解 API）
2. `nav2_bringup` 的 `nav2_params.yaml`（理解参数）
3. `slam_toolbox` 的 `mapper_params_online_async.yaml`
4. `go2_ros2_sdk` 的 driver 节点（理解 Go2 话题与 DDS）
5. `unitree_sdk2_python` 的 sportmode 示例

### 7.8 检查点与自测标准

| 时间 | 自测问题（答不上就回补） |
|---|---|
| W2 | topic/service/action 区别？QoS 两种可靠性？TF 为什么需要 tree？ |
| W4 | 画出 Gazebo → ros_gz_bridge → ROS 2 → RViz 的数据流 |
| W6 | costmap 三层各是什么？inflation 的作用？AMCL 与 slam_toolbox localization 的区别？ |
| W8 | Nav2 的 planner/controller/recovery/BT 各自职责？`followWaypoints` 的失败处理？ |
| W12 | 狗不动的排查顺序？地图漂移的 5 个原因？DDS 看不到话题怎么查？ |
| W16 | 调大 inflation 会怎样？MPPI 的 `vx_max` 与 `acc_lim_x` 关系？恢复行为何时触发？ |
| W20 | 识别结果怎样接入巡检编排？仿真回归与 rosbag 回放各能拦住哪类缺陷？ |
| W24 | 一次巡检任务的完整状态机？断网时哪些逻辑在边缘？告警如何闭环？ |

### 7.9 常见失败模式（提前避坑）

1. **教程地狱**：看了 10 个视频，没跑通 1 个 demo。→ 每个视频必须配一个动手任务。
2. **环境折腾**：花两周装双系统/编译 Gazebo。→ 先用 WSL2/Docker 拿到闭环。
3. **追求完美地图**：在办公室反复建图。→ 地图够用就行，P3 现场再精调。
4. **跳过时间戳**：直接调 Nav2 参数。→ 时间戳不齐，调参是徒劳（`1_plan/index.md` §9-2）。
5. **过早学 C++**：P0 就啃 C++ Primer。→ P0-P2 只需"够读会改"，P3 再写插件。
6. **被 Web 拖走**：接了大屏/数字孪生。→ 明确边界，只做调试面板。
7. **不写文档**：三个月后忘了怎么配。→ 每周 wiki，runbook 从第一天写。

---

## 8. 项目开发流程闭环：从第一步到最后一步

### 8.1 先理解"两条闭环"

| 闭环 | 内容 | 周期 |
|---|---|---|
| **技术闭环** | 场景 → 选型 → 采购 → 环境 → 仿真 → 实机 → MVP → 试点 → 产品化 | 12 个月+ |
| **业务闭环** | 线索 → 调研 → POC/演示 → 合同 → 交付 → 运维 → 续约 | 与项目并行 |
| **数据闭环** | 现场采集 → 标注 → 训练 → 评测 → 部署 → 现场反馈 | P2 起持续 |
| **缺陷闭环** | 现场问题 → 日志/rosbag → 复现 → 修复 → 回归 → OTA | P1 起持续 |

`1_plan/index.md` §6 的 P0-P4 是"技术闭环"的主干；下面把它拆成 9 步，每步给出**产出物、下游衔接、风险、闸门**。

### 8.2 九步详解

#### 第 0 步：场景与需求定义（P0 前 2 周）

- **目标**：把"工厂巡检"变成一个可验收的具体场景。
- **活动**：客户访谈；现场踏勘（地面材质、坡道、楼梯、沟槽、金属反光、粉尘、网络、光照）；巡检项优先级（读表/测温/异音/漏液/人员入侵）；对照 GB/T 44253-2024 与客户行业标准；竞品与报价调研。
- **产出物**：
  - 《场景需求与约束清单》（含"平层/楼梯""防爆/非防爆""室内/室外"）；
  - 巡检点位/路线初稿；
  - 验收指标草案（覆盖率、识别准确率、误报率、任务成功率、单次时长）；
  - 风险清单（含"若含楼梯，2.5D 可通行性列二期、本期不做"）。
- **衔接**：作为选型（第 1 步）与采购配置（第 2 步）的输入。
- **风险**：场景不清 → 买错本体/载荷；忽略金属反光 → P3 建图失败；忽略网络 → 断网。
- **闸门 G0**：产品/领导/客户三方确认场景边界。

#### 第 1 步：技术方案与选型（P0）

- **目标**：定架构、定 SKU、定预算科目。
- **活动**：ROS 2 Jazzy + Nav2 + Gazebo Harmonic 定案；RMW 拓扑；算力拓扑（外挂 x86 + Orin 推理）；检测模型许可（AGPL vs Apache-2.0）；ADR 记录关键取舍。
- **产出物**：
  - 本方案 `1_plan/index.md`（v1.17）；
  - 采购配置单（Go2 EDU Plus（NX 拓展坞，不含外接雷达）+ 充电桩 + 外挂 x86；可见光云台 T+3 下单，见 `4_purchase/index.md` §3.1；整机随附 9A 快充，是否另购第二个待确认）；
  - 预算总表（科目 × 阶段 × 金额/询价状态）；
  - 接口清单（话题/服务/消息/平台 API）。
- **衔接**：采购合同（第 2 步）。
- **风险**：误购 AIR/PRO（无法二开）；X 的拓展坞/供电/话题/充电桩不确认；自动回充 SKU 选错（拓展坞须 NX 版，否则二维码回充服务跑不起来）。
- **闸门 G1**：负责人签批预算与配置单；宇树书面确认二开范围。

#### 第 2 步：采购与到货验收（P0，交期 4-6 周）

- **目标**：把设备变成"可开发资产"。
- **活动**：下单；合同写入二开范围/SDK 版本/话题清单/充电桩协议/备件维保/保修（Go2 不防水不防尘）/到货验收项；到货后实测。
- **产出物**：
  - 到货验收报告：`/utlidar/cloud`、`/utlidar/robot_odom`、`/api/sport/request` 实测；雷达型号与帧率；JetPack/TensorRT 版本；Orin 型号；拓展坞网口；充电桩协议；
  - 资产台账与保修记录。
- **衔接**：环境 bring-up（第 3 步）。
- **风险**：交期延迟（P1 顺延）；配置不符；固件版本与文档不一致；充电桩交期更长（4-6 周）。
- **闸门 G2**：验收清单全绿，或书面接受偏差。

#### 第 3 步：环境与 bring-up（P0 末-P1 初）

- **目标**：让"人-机-仿真"三者能对话。
- **活动**：Ubuntu 24.04 + Jazzy 环境；DDS/RMW 拓扑（CycloneDDS vs Fast DDS、domain bridge）；网络（192.168.123.0/24）；遥操作；传感器数据；时间同步；rosbag 录制；算力拓扑（外挂 x86 上机）。
- **产出物**：
  - 环境搭建 wiki（可复现）；
  - bring-up checklist（话题、频率、QoS、TF、时间戳）；
  - 网络与算力拓扑图；
  - 第一段 rosbag。
- **衔接**：仿真（第 4 步）与实机（第 5 步）。
- **风险**：DDS 看不到话题；时间戳不齐；`/utlidar/robot_odom` 为空；CycloneDDS 与 unitree_sdk2 冲突；供电不足。
- **闸门 G3**：遥操作 + 点云 + odom 稳定。

#### 第 4 步：仿真闭环（P1）

- **目标**：在真机调参前，把逻辑跑通。
- **活动**：Gazebo world（厂房/走廊/货架）；Go2 模型；Nav2 仿真；BT XML；Simple Commander 巡点；headless CI；场景库。
- **产出物**：
  - 仿真 demo（建图 + 单点 + 航点）；
  - 参数基线（sim）；
  - CI 回归用例；
  - 场景库 v1。
- **衔接**：实机迁移（第 5 步）——注意 sim2real gap，参数不能照搬。
- **风险**：模型保真度不足；仿真参数误导；Gazebo 性能；WSL2 崩溃。
- **闸门 G4**：仿真巡检 demo 可复现。

#### 第 5 步：实机闭环（P1）

- **目标**：真机上完成"遥操作 → 建图 → 定位 → 单点导航 → 回充点"。
- **活动**：实机建图（slam_toolbox）；定位；Nav2 实机调参；金属反光初测；Web 调试面板（twist_mux + sport 桥接、时间戳对齐由研发 A 主责）。
- **产出物**：
  - 办公室地图（含版本）；
  - 实机参数包（YAML）；
  - 导航 demo 视频；
  - 问题清单与解决方案；
  - P1 验收报告。
- **衔接**：P2 巡检 MVP（第 6 步）。
- **风险**：建图质量差；定位漂移；狗不走/走偏；恢复行为失效；安全（急停/限速）。
- **闸门 G5**：P1 分层验收（必须项：遥操作 + 建图 + 仿真/实机单点导航；争取项：实机定点导航 + 回充点）。

#### 第 6 步：巡检 MVP（P2，T+3~T+6 月）

- **目标**：办公区演示级巡检。
- **活动**：点位巡逻；识别（必须：人员入侵、数字表读数即数显表 OCR；争取：指示灯、指针表读数）；平台雏形（点位-任务-告警-报表）；自动回充（需 EDU Plus 的 NX 拓展坞＋充电桩：Nav2 回桩、官方二维码回充服务对接）；数据采集-标注-训练-评测闭环；相机-云台标定。
- **产出物**：
  - 巡检 MVP（可演示）；
  - 识别模型 v1 + 数据集 v1 + 评测报告；
  - 平台 API v1；
  - 自动回充专项报告；
  - 测试用例与 rosbag 回归集。
- **衔接**：P3 试点（第 7 步）。
- **风险**：识别精度不达标；回充对接失败；平台进度落后；数据/标定缺失；许可（AGPL）。
- **闸门 G6**：MVP 验收（功能 + 指标 + 稳定性）。

#### 第 7 步：量产机改造与试点部署（P3，T+8~T+17 月）

- **目标**：真实客户现场连续运行 ≥2 周。
- **活动**：现场踏勘与建图调参（金属反光：滤波 + Denoise Layer + 安装高度 + 人工修图）；B2（IP67）上场；WiFi6 漫游；WebRTC 遥控接管；MES/工单对接首例；安全评估（GB/T 44253 参照执行；电力客户加 DL/T 1610）；客户培训。
- **产出物**：
  - 试点报告（指标、问题、改进项）；
  - 现场 runbook；
  - SLA/运维方案；
  - 商务案例与报价依据；
  - 标准符合性自测记录。
- **衔接**：P4 产品化（第 8 步）。
- **风险**：现场环境超预期；网络不稳；安全事件；客户需求变更；B2 交期；防爆认证。
- **闸门 G7**：连续运行达标 + 客户签字。

#### 第 8 步：产品化（P4，T+12 月起）

- **目标**：从"项目"变成"可复制产品"。
- **活动**：多机调度；行业模板（电力/制造/化工）；OTA 灰度与回滚；远程诊断；防爆型号评估；定价与交付包；认证。
- **产出物**：
  - 可复制交付包（硬件配置单 + 软件镜像 + 部署手册 + 培训材料）；
  - 行业模板库；
  - 运维体系（SLA、备件、远程支持）；
  - 产品定价与合同模板。
- **衔接**：销售与交付。
- **风险**：项目制惯性（每个客户都定制）；多机稳定性；供应链；售后成本。
- **闸门 G8**：首个可复制项目交付成功。

### 8.3 端到端数据流（部署后的一天）

```
平台下发例行任务
  → 狗从充电桩出发（自动回充模块确认电量）
  → Nav2 按点位导航（全局规划 + 局部避障）
  → 到点：云台转向 → 拍照/测温/读表
  → 边缘推理（外挂 x86，CPU/ONNX）→ 结果 + 置信度
  → 低置信度：上传原图，平台人工复核 / VLM 解释
  → 异常：告警 → 工单 → 通知
  → 继续下一点 → 低电回充 → 任务报告
  → 数据入库（时序 + 对象存储）→ 趋势报表
```

### 8.4 最终效果（怎么判断"做成了"）

**技术指标**

- 巡检覆盖率 100%（点位不漏）；
- 单次任务时长与人工巡检对比（目标：≥50% 效率提升）；
- 识别准确率/误报率（按识别项分别定，读表误差目标先对标行业 ~5%，再逐步收敛）；
- 任务成功率（无人工接管完成的比例）；
- MTBF（平均无故障时间）；
- 人工介入率（越低越好）。

**业务效果**

- 减少巡检员现场暴露（高温/高危区域）；
- 数据可追溯（每点位有图/有读数/有时间戳）；
- 告警-工单闭环（不是"看到了"而是"处理了"）；
- 与客户 MES/DCS 打通（巡检结果进入生产管理）。

**商业效果**

- 可报价：本体 + 载荷 + 算力 + 平台 + 集成 + 交付（`1_plan/index.md` §2-1 的拆项口径）；
- 可复制：换客户只需换地图/点位/识别项，不改代码；
- 可运维：OTA、远程诊断、备件。

> 一句话：**最终效果不是"狗会走"，而是"巡检业务闭环可交付、可复制、可计价"。**

### 8.5 全流程风险闸门（一张表）

| 闸门 | 时点 | 不通过的后果 | 兜底 |
|---|---|---|---|
| G0 场景 | P0 前 | 选型错误 | 先做 1 个平层演示场景 |
| G1 选型/预算 | P0 | 买错/超支 | EDU 优先；X 需书面确认 |
| G2 到货验收 | P0 | P1 顺延 | 合同写验收项；提前锁 SKU |
| G3 bring-up | P1 初 | 实机不可用 | 开源方案 + 宇树技术支持 |
| G4 仿真 | P1 | 逻辑未验证 | 缩小场景，先跑通单点 |
| G5 P1 验收 | P1 末 | P2 延期 | 分层验收（必须/争取） |
| G6 MVP | P2 末 | 试点无内容 | 砍识别项，保导航与平台 |
| G7 试点 | P3 末 | 无法产品化 | 换场景/换客户 |
| G8 产品化 | P4 | 停在项目制 | 模板化 + 标准化交付 |

---

## 9. 如果只记住 5 件事

1. **机器选新购笔记本（方案 A），旧机升级作保底；真正的环境是外挂 x86。** Mac 是终端，不是开发机。
2. **今天就开始：WSL2 + Jazzy + talker/listener。** 不等机器人，不等学完。
3. **验证机与外挂 x86 在 P0 同期下单。** 仿真与采购并行，不是先后。
4. **你的主线是 Python + Nav2 应用层**：配置、BT、巡检编排、仿真回归用例；C++ 插件本期不做。
5. **3-6 个月做"应用线核心"，不是"算法线核心"。** 把目标拆开，按周交付，写 wiki，别被 Web 拖走。

---

> **附：本文与 `1_plan/index.md` 的对应关系**
> §1 对应 `1_plan/index.md` §2-3、§3；§2 对应 `1_plan/index.md` §5 开发配套、§8.3 环境；§3 对应 `1_plan/index.md` §8.3；§4 对应 `1_plan/index.md` §5、§6.2 P0、§9；§5 对应 `1_plan/index.md` §3、§4 算力部署层、§10-19；§6 对应 `1_plan/index.md` §7、§8.1-8.4；§7 对应 `1_plan/index.md` §8.2-8.5；§8 对应 `1_plan/index.md` §6、§9、§10。
> 文中价格、交期、厂商政策均为 2026-11-24 前后的量级/口径，下单前须以官方或渠道书面报价为准。
