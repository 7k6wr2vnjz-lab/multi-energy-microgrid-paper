# 考虑成员供能保障约束的互联多能微电网韧性规划

张源凯

中国科学院大学工程科学学院，北京，中国

## 摘要

互联微电网发生联络线故障时，其他成员的富余发电容量可能无法弥补局部供能缺口。本文针对各成员提出停电条件下的关键负荷风险约束，并依据电热能量平衡构造筛选方法，识别决定投资容量的关键时段。302个后续日的回顾性对比表明，在增加两个规划日的条件下，所提方法消除了10个系统整体风险达标但成员风险无法同时达标的日期，基准目标值增加0.54%。在358个历史候选日中，与预排序列与约束生成法（C&CG）相比，解析筛选使追索块数由5个减至2个，精确调度检查次数由391次减至358次。进一步基于IEEE 123节点馈线构建含电压限值、无功平衡、线损及连续储能状态的容量规划模型。在100个构造的72小时事件上，两种方法以3小时为调度步长获得相同的年度目标值282.9万美元。逐小时调度实验则揭示了储能跨日结转对36小时联合停电事件中关键负荷缺供的缓解作用。

**关键词：** 互联多能微电网；韧性规划；条件风险价值；能量平衡可行性割；列与约束生成；电压约束配电网

## 1. 引言

互联微电网即使具备充足的总发电容量，停电期间仍可能有个别成员无法获得供电。联络线故障会使某一成员无法利用其他成员的富余出力，其热电联产（CHP）设备此时还需要同时满足电、热需求。因此，韧性不仅取决于供能中断的持续时间和缺供程度，也取决于缺供发生的位置 \[1,2\]。适用于正常运行的设备容量布局，在故障条件下未必合理。

互联微电网能够在极端事件期间提供分布式能源资源 \[3\]。已有多能系统规划研究对设备配置和运行调度进行联合优化 \[4,5,6\]，并考虑风险敏感交易、碳约束和极端事件 \[7,8,9\]。关于脆弱群体及公平负荷切除的研究 \[10,11\] 对容量投资提出了另一个问题：是否存在同一套可行调度，使每个成员都达到各自的供能保障要求？仅约束系统关键负荷总风险无法回答这一问题，因为某个成员较大的损失可能被其他成员较小的损失抵消。

停电持续时间、故障位置及相关设备故障是应急准备与恢复研究中的重要因素 \[12,13,14,15,16\]。本文历史算例采用预先给定的场景概率分布。供能约束的含义还取决于所采用的概率空间。例如，若停电概率为6%，停电条件下最差的10%结果仅占无条件分布的0.6%。因此，在不区分概率空间的情况下采用相同置信水平，得到的供能保障要求可能明显不同。

时序聚合与极端时段增补可以降低运行模型的规模 \[17,18,19,20,21,22\]，储能状态跨时段衔接则能够保留其长周期调节能力 \[23\]。Benders分解将投资决策与追索问题分开 \[24,25,26,27\]；多割、Pareto割、逻辑型和组合型方法以不同方式构造割 \[28,29,30,31\]。列与约束生成法（C&CG）通过向主问题加入完整追索块处理约束 \[32,33\]，分解方法也广泛应用于能源系统规划 \[33,34,35,36\]。本文关注的是哪些停电时段应当被加入主问题。对于孤立成员或成员群组，通过分析其能量平衡，有时可在求解完整调度之前判定当前容量方案存在缺供。

本文首先建立停电条件下的成员风险约束，分析其与系统整体风险约束的关系；随后由电热能量平衡推导解析下界，并将其用于C&CG的关键时段选择。通过容量位置对照以及顺序、预排序C&CG实验，分析时段选择对供能与计算的影响。进一步将容量规划问题扩展至IEEE 123节点馈线，在连续多日运行、电压约束下，采用确定性的分区关键负荷缺供电量预算考察构造事件。

## 2. 关键负荷风险与成员供能约束

### 2.1. 停电条件风险

令 i、d、s 和 t 分别表示成员、日期、联合场景和小时。当场景中至少有1小时失去主网供电时，将该场景归入停电场景集合 D。π 为无条件概率，p 为停电概率，w 为条件概率。关键负荷缺供电量 U 包含该场景日所有小时的未供电量，也包括停电时段以外的缺供。时间步长为1小时；不引起歧义时省略日期下标。

$$
p = \sum_{s \in D}\pi_{s},\quad w_{s} = \pi_{s}/p,\quad U_{is} = \sum_{t}\ell_{ist}^{c}\Delta t,\quad U_{s} = \sum_{i}U_{is} \tag{1}
$$

对于非负损失向量 X，上尾条件风险价值（CVaR）表示最不利的 1−α 概率质量对应的平均损失。下式可通过在分位点处选取所需的概率质量处理离散损失 \[37,38\]。由于损失非负，阈值取非负即可。

$$
R_{\alpha}(X;w) = \min_{z \geq 0}\left\{ z + \frac{\sum_{s}w_{s}(X_{s} - z)_{+}}{1 - \alpha} \right\} \tag{2}
$$

**命题1。** 若 p 为正，且集合 D 之外的损失均为零，则停电条件下置信水平 α 对应的无条件置信水平满足

$$
\beta = 1 - p(1 - \alpha),\quad\quad R_{\beta}(X;\pi) = R_{\alpha}(X;w) \tag{3}
$$

当停电概率不大于尾部概率质量时，在相同置信水平下，二者还满足

$$
R_{\alpha}(X;\pi) = \frac{p}{1 - \alpha}\, E(X \mid D),\quad\quad p \leq 1 - \alpha \tag{4}
$$

**证明。** 对任意非负阈值，无条件期望超额损失等于 p 乘以条件期望超额损失。将 1−β = p(1−α) 代入式（2），两个最小化目标在任意阈值处相等。对于式（4），所有正损失均能纳入无条件尾部，剩余尾部概率由零损失补足。证毕。

当整个可行域均满足正常场景零损失条件时，校准后的两类约束具有相同可行集合。基准日实验记录正常场景缺供，以核验所报告解是否满足这一前提。

### 2.2. 所有成员的共同可行调度

将总供能风险预算 ε 平均分配给 n 个成员（基准系统中 n = 3）。在同一条件概率分布下，CVaR具有单调性、正齐次性和次可加性 \[39\]。因此，成员风险约束能够推出系统整体风险的上界；式（5）在基准算例中取 n = 3。

$$
R_{\alpha}\left( \sum_{i}U_{i};w \right) \leq \sum_{i}R_{\alpha}(U_{i};w) \leq \sum_{i}\varepsilon_{i} = \varepsilon \tag{5}
$$

反向推论不一定成立。固定容量 K，令当日追索可行集合包含所有停电场景的联合调度（基准分布中为4种场景）。定义能够实现的最小最大成员风险为

$$
M_{d}(K) = \min_{x \in X_{d}(K)}\max_{i}R_{\alpha}(U_{i}(x);w) \tag{6a}
$$

追索可行集合为空时，M 取无穷大。各成员预算相等时，存在同时满足所有成员预算的调度，当且仅当 M ≤ ε/n（基准系统为 ε/3）。对成员CVaR设置共同上界，并为各成员引入独立的阈值和超额损失变量，使各成员通过同一个可行调度相互协调。若各成员具有不同的正值预算，则可改为最小化成员风险与其预算之比的最大值。

在完全相同的追索可行集合内最小化系统整体损失风险，得到整体可行性指标

$$
A_{d}(K) = \min_{x \in X_{d}(K)}R_{\alpha}\left( \sum_{i}U_{i}(x);w \right) \tag{6b}
$$

由式（5）可知，M ≤ ε/n 能够推出 A ≤ ε；基准系统 n = 3。若 A ≤ ε 且 M > ε/n，则存在满足整体预算的调度，但任何调度都至少违反一个成员的预算。若追索可行集合为空，两个最小值均为无穷大。

## 3. 容量规划与运行调度模型

### 3.1. 电热能量平衡

各成员可配置CHP、燃气锅炉、热泵、电池和储热装置。能量转换设备按照输入功率额定容量计量，储能装置按储存能量计量。可再生能源可用出力由外部数据给定。在日尺度基准网络中，各成员通过无损联络线交换电能，热量在本地平衡，如图1所示。

![Figure 1](markdown_v6_assets/main/media/Figure_01.png)

**图1. 互联综合能源系统及停电条件下的网络连通性。**（a）三成员电能共享基准网络，设备图标用于示意；（b）成员能源枢纽的电、气、热转换路径，包含CHP和锅炉效率、热泵COP、储能及关键与普通负荷；（c）基准及扩展故障场景的主网和联络线可用性。叉号和红色虚线表示不可用连接。

令 f 和 g 表示CHP和锅炉的燃气输入，h 为热泵耗电功率，r 为可再生能源利用功率，b 为购电功率，q 为净输入功率。电、热需求分别为 L 和 H。c、u 分别为储能充、放电功率，z 为弃热功率；两类削减变量分别表示关键负荷和普通负荷的未供电功率。功率单位均为kW。

$$
0.35f + r + b + u_{e} + q + \ell^{c} + \ell^{o} = L + h + c_{e} \tag{7}
$$

$$
0.45f + 0.9g + 3h + u_{h} = H + c_{h} + z \tag{8}
$$

$$
f \leq \lambda K_{f},\quad g \leq \lambda K_{g},\quad h \leq K_{p},\quad b \leq 20a,\quad r \leq \bar{r} \tag{9}
$$

$$
q_{i} = \sum_{j \neq i}q_{ij},\quad\quad q_{ij} = - q_{ji},\quad\quad|q_{ij}| \leq 4b_{ij} \tag{10}
$$

除带符号的交换功率外，各物理变量均为非负；削减量不得超过相应电力需求。主网和联络线可用性决定可传输功率的连接，λ 表示燃气额定输入的可用比例，在基准实验中取1或0.8。式（8）将热量平衡设置为硬约束，故应急调度必须同时满足热需求与关键负荷风险预算。日尺度模型采用无损有功功率交换，第5.4节馈线模型进一步考虑线损、爬坡和电压。

### 3.2. 储能与备用

两类储能装置的小时末能量状态为 S，额定储能容量为 B。充电和放电效率均取0.95，充放功率上限均为每小时0.5B。日尺度匹配对照将初始和终止荷电状态设置为50%。连续事件模型衔接72个小时状态，初始和终止荷电状态仍为50%；设置逐日检查点的对照模型在中间午夜另行施加相同的50%约束，因而其可行集合包含于连续结转模型的可行集合。

$$
S_{t} = S_{t - 1} + 0.95c_{t}\Delta t - u_{t}\Delta t/0.95,\quad 0.2B \leq S_{t} \leq B \tag{11}
$$

$$
0 \leq c_{t},u_{t} \leq 0.5B,\quad\quad S_{- 1} = S_{23} = 0.5B \tag{12}
$$

基准日上调备用需覆盖10%的关键负荷需求。电池备用同时受剩余放电功率和小时末可用能量约束，持续响应时间 τ = 1 h；其余备用由CHP可用增发能力承担。

$$
0 \leq b^{R} \leq 0.5B_{e} - u_{e},\quad\quad\tau b^{R} \leq 0.95(S_{e} - 0.2B_{e}) \tag{13}
$$

$$
0.35(K_{f} - f) + b^{R} \geq 0.1 \times 0.6L \tag{14}
$$

备用约束作用于基准日的计划运行状态。在应急调度中，已配置的备用容量可用于供能；本模型讨论静态备用，不涉及频率动态过程。

### 3.3. 成本目标与历史日期约束

基准日选为2019年10月1日。向量 cᶜᵃᵖ 表示单位容量费用。场景费用 C 在各场景中含有相同的容量费用，经过概率加权后只计入目标一次。目标函数综合各成员费用的无条件期望值及CVaR \[7\]。V 为储能总吞吐量，上标 b 对应购电电价。

$$
C_{is} = (c^{cap})^{\top}K_{i} + \sum_{t}\left\lbrack 0.32(f + g) + c_{t}^{b}b + 30\ell^{c} + 2\ell^{o} + 0.015V + 0.01z \right\rbrack\Delta t \tag{15}
$$

$$
J = \sum_{i}\left\lbrack 0.98\sum_{s}\pi_{s}C_{is} + 0.02R_{0.9}(C_{i};\pi) \right\rbrack \tag{16}
$$

$$
\min_{K,x_{0}}J\quad s.t.\quad(K,x_{0}) \in \mathcal{F}_{0},\quad M_{d}(K) \leq \varepsilon/3\quad(d \in \mathcal{T}) \tag{17}
$$

基准日约束覆盖5种场景，包括成员风险、备用要求及每个成员350/3 kg的期望排放上限。燃气输入和购电的排放系数分别为0.202和0.92 kg/kWh。额外加入的日期施加4种停电场景的供能可行性约束，不另设排放上限。保持基准日目标不变，以统一的数值成本单位（CU）比较不同供能要求下的增量成本。年度投资及运行费用在独立的馈线算例中分析。

## 4. 基于能量平衡的关键时段筛选

### 4.1. 电热耦合能量下界

考虑非空成员子集 A 及停电场景 s 中持续 h 小时的连续时间区间 I。本节容量均为子集 A 内的容量之和。令 Q 表示区间 I 中经可用边界联络线输入 A 的最大电量，内部功率交换相互抵消。N 表示关键负荷扣除可再生能源可用电量和边界最大输入电量后的净需求。对任一种储能，带持续时间参数的 B 表示其净能量供给上界。

$$
N_{AIs} = \sum_{i \in A,t \in I}(0.6L_{ist} - {\bar{r}}_{ist})\Delta t - Q_{AIs} \tag{18}
$$

$$
B_{j}(h) = \min(0.5h,0.76)K_{j},\quad\quad j \in \{ e,h\} \tag{19}
$$

储能供能上界可从两个方面推导。对能量状态方程求和，区间净放电量等于储能状态下降量乘以放电效率，并扣除充放电损耗。由于可用状态范围为额定容量的20%至100%，这部分状态变化最多可向外供给0.95 × 0.8B = 0.76B的能量。另一方面，最大放电功率为每小时0.5B，因此持续 h 小时的区间至多获得0.5hB。取二者较小值，即可得到不依赖区间内充电行为及午夜位置的有效上界。这一区别对应短时故障的功率受限与长时故障的能量受限。

去掉普通负荷和热泵耗电项，可得到纯电缺供下界 E；将热量平衡除以热泵性能系数后代入电量平衡，可得到电热耦合缺供下界 T。带子集和区间下标的 H 表示累计热需求。以下两式假定设备额定能力全部可用。

$$
E_{AIs} = N_{AIs} - 0.35hK_{f} - B_{e}(h) \tag{20}
$$

$$
T_{AIs} = N_{AIs} + H_{AIs}/3 - 0.50hK_{f} - 0.30hK_{g} - B_{e}(h) - B_{h}(h)/3 \tag{21}
$$

每单位CHP燃气输入可产生0.35单位电能和0.45单位余热。若热泵COP为3，余热最多可替代0.15单位耗电，故电热耦合系数为0.50。弃热及其他供热设备影响这一折算量的可实现程度，纯电和电热耦合两类下界因而能够识别不同的供能瓶颈。对所有连续区间取最大值，可避免重复计算同一段缺供电量。

$$
Z_{As} = \max_{I \subseteq I_{s}}\{ 0,E_{AIs},T_{AIs}\},\quad\quad B_{d}(K) = \max_{A \neq \varnothing}\frac{R_{\alpha}(Z_{A};w)}{|A|} \tag{22}
$$

**命题2（必要区间条件）。** 式（22）所定义的当日解析下界 B 不大于式（6a）的最小可行最大成员风险 M。

**证明。** 对任意可行调度，扣除必需供热耗电后，区间内关键负荷的已供电量受本地可用电能、储能净输出和边界输入电量限制。式（20）和式（21）分别给出成员子集缺供电量的下界。由于区间之外的缺供非负，不等式对于整日缺供电量仍然成立，故各场景下成员损失之和均不小于 Z。由CVaR的单调性和次可加性，Z 的CVaR不大于成员各自CVaR之和；除以子集大小后，不大于该调度下的最大成员CVaR。对成员子集取最大、再对可行调度取最小，即得结论。证毕。

### 4.2. 日期选择与停止准则

图2给出了基于时段能量下界的追索块选择、精确分离及有限场景集可行性验证流程。

![Figure 2](markdown_v6_assets/main/media/Figure_02.png)

**图2. 物理能量下界驱动的日期筛选与验证。**（a）基准日数据和停电条件风险校准；（b）成员子集及连续时段内的能量缺口计算；（c）受限主问题、下界引导的追索块加入和精确分离。两块收敛轨迹来自358日基准算例。

**步骤1。** 求解仅包含基准日及已选日期的主问题。对每个选定日期引入覆盖4种停电场景的完整24小时追索块，各日期之间仅共享投资容量。对候选集计算式（22）。三成员系统共有7个非空成员子集。对于给定持续时间和子集，容量系数在各区间内保持不变，因此每种缺供表达式只需保留最大的右端项。

**步骤2。** 若最大区间下界超过成员风险预算10⁻⁶ kWh以上，将对应日期的追索块加入主问题并重新求解。否则，按照预设候选顺序求解式（6a），在发现首个精确违约时加入追索块。终止轮对候选集进行完整检查；追索问题本身不可行也属于违约。

**步骤3。** 完整检查通过后终止。受限主问题给出完整问题的目标下界。此时主问题的容量解对所有日期均存在可行调度，且达到该下界。独立日追索、精确求解以及筛选与约束域一致的条件下，所得解在容差范围内达到有限候选集最优。每次未通过的迭代均加入一个新日期；受限主问题不可行也意味着完整问题不可行。

最大输入与储能供能上界放松了网络及跨时段约束。若解析下界超过预算，则该日期必然不可行；下界达标是可行的必要条件，最终由精确调度检查确认。减少子集枚举可以降低计算量，同时保留不等式的有效性。

### 4.3. 多网络拓扑及局部停电的扩展

将微电网网络表示为图，每个成员对应一个顶点，每条联络线对应一条具有容量约束的无向边。式（18）的 Q 为区间 I 内横跨子集 A 边界的所有可用联络线传输容量之和，因此与具体网络拓扑无关。当仅部分成员失去主网供电时，令 b̄ 为对应该小时的购电功率上界（断开成员取零）；式（20）和式（21）中的 N 调整为

$$
N_{AIs}' = N_{AIs} - \sum_{i \in A,t \in I}\bar{b}_{ist}\Delta t \tag{23}
$$

其中 Δt 为1小时。若整个区间内燃气输入上限为额定容量的固定比例 λ，则式（20）和式（21）中的CHP及锅炉贡献相应乘以 λ。内部电能交换抵消后，保留的边界输入和主网输入仍是供能上界，因而命题2的证明保持成立。对随小时变化的设备可用性，可将各小时上界求和。任意非空子集族均可得到有效但可能较松的下界，最终仍需对候选日进行完整的最小最大风险检查。规模对照中各成员预算固定为2/3 kWh，整体预算为2n/3 kWh。

### 4.4. 能量下界与可行性分离

令 e = ε/n 为共同的成员风险预算。对固定容量向量 K，M_d(K) 表示日期 d 的精确最小最大调度问题最优值；当硬约束追索不可行时取正无穷大。成员供能约束在容量空间上的投影为满足所有候选日 M_d(K) ≤ e 的容量向量集合。Benders分解或C&CG的受限投资主问题均为该集合的松弛。以下由物理模型直接构造一族有效不等式。

对选定成员子集 A 和场景 s，纯电及电热耦合区间缺供下界可写为仿射表达式 a_j − b_jᵀK，其中 j 表示区间及缺供类型，并包含零表达式。各表达式的最大值 L_As(K) 为凸分段仿射函数。条件CVaR可表示为风险包络中 Σ_s θ_s L_As(K) 的最大值，其中 0 ≤ θ_s ≤ w_s/(1−α)，且 Σ_s θ_s = 1。该表示对应按损失大小分配尾部概率质量，包括分位点处的部分概率 \[37,38\]。对于每个场景选定的任一区间表达式与任意可行 θ，以下不等式是供能可行的必要条件：

$$
\sum_s \theta_s (a_{js} - b_{js}^{\top}K) \leq |A|e. \tag{24}
$$

该不等式在容量空间上全局有效。各仿射表达式不大于所有区间的最大值，任意可行尾部权重对应的加权值也不大于CVaR。由命题2，该下界不大于 |A|M_d(K)。在当前容量解 K̄ 处选择使各场景缺供最大化的区间及最优尾部权重，即可使式（24）达到解析下界；当其超过预算时，对应不等式提供一个显式的可行性分离条件。

在原始变量的实现中，解析下界判定为违约的日期将其完整的场景列与约束加入主问题 \[32\]。一个追索块能够同时表达多条容量空间不等式所对应的调度结构。解析筛选用于优先识别违约块，精确分离处理受网络和时序限制的其他情形。补充材料S1给出了对偶割实现及对比实验。

对偶方法中的精确割和解析割均保留全部可行容量。原始变量的追索块方法对每个候选至多加入一次，因为完整调度约束阻止可行主问题解在同一追索块再次违约。主问题精确求解后，逐一检查所有未加入日期可以确认有限候选集上的可行性；可行解达到主问题下界时，即在求解容差内达到最优。补充材料S1介绍对偶实现，第6节进一步比较日期顺序和筛选对追索块数量与精确检查次数的影响。

## 5. 算例设置

### 5.1. 公开时序数据、构造负荷及停电场景

逐小时电力需求、太阳能及陆上风电出力取自Open Power System Data（OPSD）2020年10月6日版本 \[40,41\]。成员1至3分别使用德国—卢森堡竞价区、西班牙、法国的时序数据。通过9个固定缩放系数，将2019年10月1日的平均电力需求分别调整为6、7和8 kW，光伏峰值为9、7和5 kW，风电峰值为2、2.5和3 kW。所有日期采用相同的缩放系数。图3（a）给出基准日负荷及可再生能源可用出力。公开数据用于描述时序变化，负荷规模、联络线容量及热需求根据构造网络设定。

$$
H_{it}^{0} = 4.8 + 0.6(i - 1) + 1.6e^{- ((t - 7)/3)^{2}} + 1.2e^{- ((t - 20)/3)^{2}} \tag{25}
$$

其中成员 i 从1开始编号，t 为0—23的UTC小时。基准热负荷曲线逐日重复。表1列出场景假设：负荷倍率同时作用于电力及热力需求，负荷和可再生能源倍率适用于全天，主网和联络线故障仅在所列时段发生。场景概率为预先设定的权重。

**表1. 联合场景及无条件概率**

| **场景** | **概率** | **时段（UTC）** | **光伏/风电倍率** | **负荷倍率** | **联络线** |
|:-----------------|----------:|:-------------|---------:|---------:|:-----------|
| 正常 | 0.940 | 无 | 1.00 | 1.00 | 可用 |
| 短时停电 | 0.030 | 18—19 | 0.85 | 1.00 | 可用 |
| 中等时长停电 | 0.020 | 17—20 | 0.55 | 1.05 | 可用 |
| 复合停电 | 0.006 | 16—21 | 0.25 | 1.10 | 可用 |
| 复合停电并孤立 | 0.004 | 16—21 | 0.25 | 1.10 | 断开 |

表中停电起止小时均包含在内。4种停电场景的条件权重分别为1/2、1/3、1/10及1/15。

单个成员的CHP燃气输入、锅炉燃气输入及热泵电力输入容量上限分别为45、25和12 kW，两类储能上限均为40 kWh。日尺度基准容量费用系数依次取1.80、0.35、0.60 CU/kW和1.00、0.30 CU/kWh。购电费用在UTC 08—16时为0.75 CU/kWh、17—21时为1.00 CU/kWh，其他时间为0.45 CU/kWh。补充材料S2保留原始经济假设。CU为数值基准单位，馈线投资采用美元计价。

### 5.2. 时间窗口、对照方案与求解设置

历史窗口为2018年11月1日至2019年10月31日，包含359个完整UTC日（含基准日）；后续窗口为2019年11月1日至2020年8月31日，包含302日。当9项数据中任一小时值缺失或为负时，剔除整个日期，两个窗口分别剔除6日和3日。全部投资规划日期均选自历史窗口。全年回顾性对比在最初的10月回放之后开展。

**表2. 容量配置对照方案**

| **方案** | **候选集** | **额外约束** |
|:---------|:-------------|:------------------------------------------------|
| D | 无 | 仅基准日 |
| P | 10月 | 加入10月23日（系统整体负荷峰值最高日） |
| E / H | 10月 | 分别施加全部纯电或电热耦合下界，不加入完整追索块 |
| F | 10月 | 按式（22）选取日期并精确检查所有候选日 |
| Peak2 | 全年 | 加入系统整体负荷峰值最高的两个日期 |
| Net2 | 全年 | 加入16—21时压力净需求最大的两个日期 |
| Y | 全年 | 按式（22）选取日期并精确检查所有候选日 |
| G | 全年 | 每轮完整检查含基准日在内的各日80%燃气输入能力条件下的追索可行性 |

净需求定义为16—21时各小时基准电力需求的0.66倍减去可再生能源可用出力的0.25倍并求和。方案G保留额定工况基准日目标，并对基准日及其他候选日另行检查燃气降额条件。

在固定容量下，对各日期分别求解最小整体风险和最小最大成员风险问题。两类优化采用相同的4种停电场景、物理约束及信息，并允许已配置备用参与调度。另行进行5场景经济调度回放，最小化期望运行成本，不施加风险和备用约束，并将每成员期望排放上限设为1,000/3 kg，其整体风险记为 R。表4主要使用最小整体风险 A 和最小最大成员风险 M，预算超限判断容差取10⁻⁶ kWh。

稀疏线性模型对原CVXPY/CLARABEL的5个目标值复现误差不超过1.76 × 10⁻⁵ CU，复现成员风险约束下基准目标278.34332345 CU；两组各30个固定容量风险的复现误差不超过5 × 10⁻⁸ kWh。重复计时对照采用SciPy 1.18.1/HiGHS、单求解器线程，原始和对偶可行性容差均为10⁻⁸，供能超限容差为10⁻⁶ kWh。

### 5.3. 分解算法对照

三种主要对照使用相同的基准日目标、供能约束、容量界限及候选集。顺序C&CG按时间先后加入首个违约日期的完整追索块；预排序C&CG按预定的整体压力净需求（16—21时0.66L − 0.25R）降序，使用相同的分离方法。区间引导C&CG在精确分离前优先加入解析下界判定的最大违约日期；无下界违约时，按时间先后开展精确分离。三种方法在终止时均完成精确扫描，并进行独立的最终最小最大风险审计。补充材料S1列出直接及批量对偶割对照。

匹配算例包括三成员全连接网络和五成员辐射状网络，均采用24个预先指定的候选日：每月选取一个最接近标准化月特征质心的真实日及一个压力净需求最大的日期，剔除基准日。五成员算例联络线额定容量为4 kW，采用复制的区域曲线及适度正弦扰动。完整基准算例包含358个非基准日。每种方法均在独立串行进程中以单求解器线程运行3次，各轮交替执行顺序。总运行时间含主问题构建及求解、筛选和精确分离，不含独立终止审计；后者单独记录。计时报告中位数及全距。

### 5.4. 电压约束馈线及连续事件容量投资

馈线算例采用公开的IEEE 123节点馈线拓扑 \[42,43\] 以及Mostafa整理的分相节点负荷额定值 \[44\]。合并调压器别名节点并删除3个无负荷开口联络终端后，网络包含123个母线与122条支路。85个带负荷母线的额定总负荷为3,490 kW。采用归一化的OPSD区域时序数据缩放节点额定负荷和可再生能源曲线，本地热负荷及可再生能源安装规模采用构造数据。利用额定负荷加权的最远点选址法布置8个能源枢纽，将各母线分配至最近的枢纽。

各能源枢纽包含第3节5类容量选项及本地热量平衡，每个母线均施加有功、无功平衡和关键、普通负荷削减约束。双向有功发送功率的非负线性损耗比例 ℓ 取0.008乘以线路长度（千英尺），变压器取0.0127。支路额定容量假定为每个标注相1,500 kVA，变压器为150 kVA。采用保守的线性视在功率包络 |Q| + P⁺ + P⁻ ≤ 额定容量约束有功、无功的联合输送能力。CHP燃气输入爬坡限制为每小时额定容量的50%。

对通电支路 i—j，令带符号的有功发送功率 P = P⁺ − P⁻，无功潮流为 Q，引入平衡等效线性电压方程 v_i − v_j = 2(r_ij P + x_ij Q)，其中 v 为标幺电压的平方，且0.95² ≤ v ≤ 1.05² \[45\]。等效阻抗采用公开阻抗矩阵 \[46\]，多相线路取自阻抗减互阻抗项的均值，并按线路长度和相数缩放（电压基值4.16 kV）；变压器以自身额定值为基准，电阻及电抗分别取1.27%和2.72%。闭合开关的模型阻抗取零。无功需求遵循各节点负荷的 Q/P 比。变电站和CHP枢纽可提供无功支撑，分别以可用主网功率每kW对应0.60 kvar及可用CHP电功率额定值每kW对应0.50 kvar为上限。每个通电连通分量在变电站或指定孤岛枢纽设一个电压参考节点。83、88、90和92号母线原有电容器组分别提供600、50、50和50 kvar的连续可调补偿。4个公开的调压器位置以±0.20的连续电压平方偏移模拟约±10%的调压范围。该平衡近似采用连续控制。

各事件跨越连续72小时，并采用第3.2节的储能状态结转条件。三类构造压力场景分别设置30、48和36小时的主网—联络线联合停电，停电期间燃气可用比例依次为0.85、0.70、0.60，负荷倍率为1.10、1.20、1.15，可再生能源倍率为0.35、0.20、0.25。故障联络线位于预先指定的分区边界。由于构造事件没有估计发生频率，采用确定性的分区关键负荷缺供电量预算：每个分区在每个事件中的预算为0.72 h乘该区额定负荷。各分区均须满足热量平衡。

候选池包含1,000个历史连续窗口与事件类型组合，从中按等距索引选出可复现的100个事件进行联合投资优化。该实验将连续3个小时的功率取平均，形成3小时调度步长，以保持能量一致；停电切换均位于步长边界。储能能量平衡、吞吐费用及关键负荷缺供电量按步长积分，爬坡上限调整为3小时。储能机制对照另行采用完整72小时逐小时模型。投资目标为年化设备费用和一个中位正常72小时运行块费用（权重365/3）之和，极端事件块仅施加供能可行性约束。两种C&CG采用相同的100个事件、正常运行块及投资费用。预排序C&CG按照事先计算的整体关键净需求加热需求/COP排列事件；区间方法优先加入归一化下界最大正违约的事件，必要时再采用预排序精确分离。两种方法均跳过已施加约束的事件块。

年度设备费用包括按6%折现率计算的资本回收费用与固定运维费用。CHP采用美国环保署EPA的100 kW机组基准（2,900美元/kW电输出，乘以0.35折算为燃气输入额定容量费用）\[47\]。NREL ATB 2024b给出2小时电池包费用215美元/kWh、逆变器费用97.5美元/kW，逆变器与储能折算比取1.67 \[48\]。电池安装费用另含假定的110美元/kWh系统辅助设备费用；锅炉、热泵和储热装置单位输入容量费用分别设为110、400美元/kW及45美元/kWh。电价、气价采用EIA 2024年商业用户平均值0.1275美元/kWh和10.07美元/千立方英尺（天然气热值取1,036 Btu/cf）\[49,50\]。

以储能充放电吞吐费用215/(2 × 0.8 × 4,000) = 0.03359美元/kWh估计电池循环损耗 \[51\]。热储能吞吐费用为0.003美元/kWh，关键和普通负荷缺供惩罚分别为10和0.5美元/kWh。CHP、锅炉、热泵、电池和储热装置的寿命分别为20、20、15、12和20年，固定运维费用占投资的比例依次为2.5%、1.5%、2%、1.5%和1%。

馈线解析筛选作用于全馈线、各分区以及支路故障形成的各连通分量。对于群组 G，其供能预算为与 G 相交的所有分区预算之和；根据逐小时燃气可用性缩放CHP及锅炉贡献。对节点有功平衡式求和，内部交换功率除非负线损外相互抵消；放松线损、电压及爬坡约束，可获得由主网、边界传输、本地转换和储能供给电量的上界。将热量平衡除以COP得到耦合缺供下界，并用纯热平衡检查强制供热要求。群组内各连续区间的纯电与电热耦合正缺供下界最大值均不得超过群组风险预算，纯热缺供下界须为零。这些条件均为电压约束精确追索可行的必要条件，而检出率随已安装设备组合变化。加入被解析判定违约事件的完整追索块即可排除当前不可行容量；有限集合终止性与第4.4节相同。对4种容量组合分别在所选事件上开展精确3小时调度审计。

## 6. 算例结果与分析

### 6.1. 风险校准与成员供能分配

停电概率为6%时，停电条件下90%置信水平对应的无条件置信水平为99.4%。基准日不设风险约束、采用未校准的全场景90% CVaR及采用条件均值这三种方案的目标均为278.0545 CU，条件整体风险均为5.3013 kWh。采用停电条件下的成员预算后，整体风险降至2 kWh，仅需增加0.2888 CU；校准后的无条件约束给出相同的目标值。当停电概率降至2%时，未校准的90%约束在条件尺度上允许29.6184 kWh的风险（图3）。7种概率权重设定对应的解在正常场景中的关键负荷缺供均为零。

即使概率校准正确，整体风险约束仍允许不均衡的成员供能。整体预算为2 kWh时，存在最优调度使最大成员风险为0.9501 kWh，超过2/3 kWh的均分预算；施加成员预算后，目标仅由278.3248 CU增加至278.3433 CU。较小的成本变化即可影响供能在网络中的分布。共同调度下的最小最大风险检验能够判定所有成员预算是否可同时达到，而不依赖某一特定的整体最优调度。

![Figure 3](markdown_v6_assets/main/media/Figure_03.png)

**图3. 基准日电力时序曲线及不同风险标准的影响。**（a）基准日电力时序；（b）三类风险标准下的整体风险。灰色阴影为6小时复合停电时段。

### 6.2. 基于区间能量平衡的缺供定位

方案F的103个不可行日期中，能量平衡下界识别出102个（图4）。未检出的2019年12月18日，解析下界为0.6423 kWh，而精确调度风险为0.9100 kWh。由于下界允许有利的起始储能状态和最大边界输入同时出现，只有将储能轨迹与网络调度共同纳入约束后，才显现额外缺供。解析筛选优先识别明确的物理供能缺口，精确调度处理剩余日期。

![Figure 4](markdown_v6_assets/main/media/Figure_04.png)

**图4. 解析下界检出能力及违约日期的季节分布。**（a）方案F解析下界与精确风险；（b）2019年11月至2020年8月各月成员供能不可行日期数。

### 6.3. 相同规划日期数下的供能表现

由仅约束基准日的方案D扩展至10月全部候选日方案F，基准目标增加1.42%，后续违约日数由157降至103；其中102日发生在11月至次年3月。采用全年候选日的方案Y仅有1个后续违约日。依据系统峰值和净需求选择额外两个规划日的Peak2及Net2，后续违约分别为14日和11日，历史违约分别为16日和5日。冬季供热需求上升、本地发电不足与联络线不可用可能同时发生，仅凭整体峰值难以识别这些成员级供能约束。

**表3. 基准日目标值及总装机容量**

| **方案** | **J（CU）** | **CHP** | **锅炉** | **热泵** | **电池** | **储热** |
|:---------|------------:|---------:|---------:|---------:|---------:|---------:|
| D          |   278.3433 |  34.922 |      4.879 |  7.000 |       3.779 |          0.000 |
| P          |   280.3850 |  39.160 |      2.663 |  6.858 |       3.071 |          0.899 |
| E          |   281.2430 |  39.992 |      0.000 |  7.000 |       4.146 |          0.000 |
| H          |   281.8070 |  40.022 |      2.486 |  6.944 |       4.078 |          0.337 |
| F          |   282.3076 |  40.535 |      2.402 |  6.887 |       4.147 |          0.679 |
| Peak2      |   297.1611 |  49.734 |      1.746 |  6.944 |       5.072 |          0.337 |
| Net2       |   298.8308 |  50.989 |      1.463 |  6.902 |       4.547 |          0.589 |
| Y          |   300.4590 |  52.153 |      1.002 |  6.960 |       4.386 |          0.238 |
| G          |   323.6406 |  65.119 |      1.296 |  7.000 |       4.557 |          0.000 |

CHP、锅炉（GB）和热泵（HP）均为输入额定功率（kW）；电池及储热容量单位为kWh。

**表4. 302个测试日的整体与成员供能可行性**

| **方案** | **A均值** | **A超限日数** | **M超限日数** | **A达标、M超限** | **M最大值** |
|:---------|----------:|------------:|------------:|---------------:|---------:|
| D | 6.6518 | 143 | 157 | 14 | 15.1563 |
| P | 3.4279 | 106 | 120 | 14 | 11.4234 |
| E | 3.7063 | 103 | 127 | 24 | 11.0920 |
| H | 2.5987 | 91 | 107 | 16 | 10.2085 |
| F | 2.2771 | 87 | 103 | 16 | 9.7406 |
| Peak2 | 0.0912 | 3 | 14 | 11 | 4.7919 |
| Net2 | 0.0595 | 1 | 11 | 10 | 4.8190 |
| Y | 0.0228 | 1 | 1 | 0 | 4.8395 |
| G | 0.0113 | 1 | 1 | 0 | 3.4096 |

A、M 单位均为kWh，超限阈值分别为2和2/3 kWh，判断容差为10⁻⁶ kWh。第5列为相同物理约束下整体预算达标但成员预算未达标的日期数。

Net2与Y均增加两个规划日，因此二者可以用于比较日期选择的影响。302个后续日中，各容量方案经济调度的整体风险 R 与最小整体风险 A 误差均不超过10⁻⁸ kWh。Net2有10日满足整体预算但无法同时满足成员预算；方案Y消除了这10日的整体—成员不一致，基准目标增加1.6283 CU（0.54%）。两种方案均有1个整体风险超限日，其最大成员风险分别为Y的4.8395 kWh和Net2的4.8190 kWh。改进主要体现在成员供能违约次数的减少。

### 6.4. 设备容量位置与成员缺供

供能缺口集中在联络线断开的成员。Net2整体可行而成员不可行的10个日期中，解析下界取到最大值的成员均为复合联络线故障场景中的成员2。以2020年1月22日为例，该成员16—21时净关键负荷需求为33.171 kWh，本地CHP和电池在有利的区间松弛下最多分别供给30.318及0.896 kWh。由此得到物理缺口1.957 kWh，经过场景尾部加权后为1.304 kWh，与精确成员风险1.316 kWh接近；方案Y同日的风险为0.106 kWh（图5）。联络线不可用时，其他成员的富余电力无法弥补这一局部缺供。

等容量增配实验进一步验证了联络线故障下容量位置的作用。成员2增加1.053 kW CHP燃气输入容量，使Net2成员违约日数从11降至1；在成员1或3增加相同容量，违约日数仍为11。在3个位置增配的基准目标分别为300.6120、300.6243和300.6787 CU。成员3增配则使最大成员风险降至4.5732 kWh。因此，应结合服务频次或最大缺供程度等指标选择容量位置。

![Figure 5](markdown_v6_assets/main/media/Figure_05.png)

**图5. 整体达标但成员不达标日期的风险及能量缺口。**（a）Net2的10个整体可行、成员不可行日期及方案Y的对应风险；（b）2020年1月22日成员2的累计关键净需求与本地供能上界。

![Figure 6](markdown_v6_assets/main/media/Figure_06.png)

**图6. CHP布局及燃气可用性的影响。**（a）不同位置增配相同CHP容量；（b）额定燃气能力及降额20%情况下的成员供能违约日数。

### 6.5. 异常负荷观测及燃气可用性

方案Y唯一违约日为2020年7月7日。UTC 17:00时OPSD记录法国电力负荷158,000 MW，而相邻小时分别为49,768和46,325 MW。采用固定缩放系数及6小时停电场景倍率后，成员3该小时关键负荷需求为17.712 kW，可再生能源、CHP及电池最多分别提供0.772、8.415和1.265 kW。联络线断开时，剩余缺供约7.259 kWh；该场景对成员条件风险下界的贡献约为4.840 kWh。

RTE最终数据在UTC 17:00和17:30记录的负荷分别为49,353和49,063 MW \[52\]。若采用二者均值49,208 MW，或OPSD相邻小时的均值48,046.5 MW替代原观测，方案Y当天的 M 均降为零。主表仍采用原始OPSD观测；该回放反映7月异常违约对这一观测值的敏感程度。

与个别异常负荷相比，燃气持续可用性对日尺度方案的影响更大。停电期间燃气输入降额20%，使方案Y的成员违约由1日增至128日，这是由于CHP发电及余热供给同时下降。若规划阶段即针对这一降额条件配置设备，CHP输入由52.153增至65.119 kW，基准目标增加7.72%，后续违约降至1日。若全天取消电力共享，Y最大成员风险由4.840增至7.259 kWh。可见，在相关性故障中，燃气连续供应及现场燃料储备也是容量规划的重要考虑因素 \[53\]。补充材料给出其他电池价格、季节及燃气敏感性结果。

**表5. 不同运行条件下成员违约日数与最大 M（kWh）**

| **运行条件** |       **D** |       **F** |      **Y** |    **G** |
|:-------------------------|------------:|------------:|-----------:|---------:|
| 基准 | 157 / 15.16 |  103 / 9.74 |   1 / 4.84 | 1 / 3.41 |
| 停电前储能状态固定为50% | 160 / 15.77 | 108 / 10.55 |   1 / 4.84 | 1 / 3.41 |
| 全天无电能共享 | 160 / 21.87 | 105 / 14.61 |   1 / 7.26 | 1 / 5.11 |
| 停电提前6小时 | 110 / 12.17 |   44 / 7.54 |   0 / 0.00 | 0 / 0.00 |
| 燃气输入降额20% | 302 / 22.84 | 264 / 18.33 | 128 / 7.70 | 1 / 4.81 |

各单元格依次为成员供能不可行日期数与最大 M（kWh）。预停电荷电状态锁定同时作用于两类储能；联络线故障与主网停电同步移动。

### 6.6. 能量筛选对追索块选择的影响

表6比较3种匹配的C&CG方法。解析方法根据当前容量方案的物理缺供程度识别候选时段，而非单纯依赖固定的历史排序或日期先后顺序。

**表6. 匹配C&CG对照结果（每个算例串行重复3次）**

| **成员数/日期数** | **方法** | **精确调用** | **追索块** | **目标值（CU）** | **中位时间s（全距）** |
|:---------|:------------------|--------:|------:|----------:|---------------:|
| 3 / 24 | 顺序C&CG | 42 | 5 | 299.0962 | 2.20 (2.17--2.26) |
| 3 / 24 | 预排序C&CG | 30 | 2 | 299.0962 | 0.91 (0.89--0.95) |
| 3 / 24 | 解析筛选+追索块 | 24 | 2 | 299.0962 | 0.83 (0.81--0.83) |
| 5 / 24 | 顺序C&CG | 36 | 4 | 476.0182 | 4.46 (4.44--4.58) |
| 5 / 24 | 预排序C&CG | 25 | 1 | 476.0182 | 1.42 (1.40--1.42) |
| 5 / 24 | 解析筛选+追索块 | 24 | 1 | 476.0182 | 1.45 (1.39--1.52) |
| 3 / 358 | 顺序C&CG | 1222 | 27 | 300.4590 | 88.78 (88.15--93.82) |
| 3 / 358 | 预排序C&CG | 391 | 5 | 300.4590 | 7.04 (6.91--8.60) |
| 3 / 358 | 解析筛选+追索块 | 358 | 2 | 300.4590 | 5.70 (5.53--5.93) |

精确调用次数不含独立最终审计。所有运行在规定容差内的审计最大 M 均为2/3 kWh，最终目标误差不超过10⁻⁵ CU。

![Figure 7](markdown_v6_assets/main/media/Figure_07.png)

**图7. 精确分离次数、主问题追索块与重复计时。**（a）358日受限主问题收敛轨迹；（b—c）24日与358日匹配算例的调用次数；（d）358日对照的3次串行重复运行时间（中位数及全距）。

在358日完整候选集中，顺序C&CG加入27个追索块并求解1,222次精确分离问题。解析筛选直接选出1月24日与15日，使用2个追索块、358次调用达到相同的300.4590 CU最优目标。预排序C&CG则需要5块和391次调用。当固定候选顺序与当前容量方案的实际供能缺口不一致时，随容量更新的解析下界有利于选出决定服务边界的日期。

358日算例的3次运行中，预排序C&CG中位用时为7.04 s（6.91—8.60 s），解析筛选为5.70 s（5.53—5.93 s）。与预排序相比，三成员24日、五成员24日、三成员358日三组算例的精确调用降幅分别为20%、4%和8.4%；五成员算例采用筛选后的中位用时略高（1.45 s对1.42 s）。筛选节省的时间取决于免除的调度检查次数，同时也受解析计算及主问题重构开销影响（图7）。

### 6.7. 电压约束馈线的容量投资及储能作用

在100个构造事件上，两种方法均获得年度目标约2,829,037美元，分别选出2个事件块；预排序C&CG和解析方法的精确分离次数分别为103与98。两种方法找到相同的紧约束事件块。正常运行块的运行费用在极端事件决定的容量约束下进行优化。

**表7. 123节点电压约束容量投资的匹配对照**

| **方法** | **精确调用** | **事件块** | **变量数** | **约束行数** | **年度目标（美元）** |
|:---------------|:--------|-------:|-----------:|-----------:|--------------:|
| 预排序 | 103             |          2 |        77,944 |   63,312 |   2,829,036.84 |
| 解析筛选 | 98              |          2 |        77,944 |   63,312 |   2,829,036.84 |

100个构造的72小时事件采用24个3小时步长，并施加相同的硬供能预算。终止时，各未加入的事件均通过精确调度检查。年度运行费用采用加权正常运行块估计。

基准费用条件下，最优配置安装10,093.7 kW CHP燃气输入容量，锅炉、热泵、电池及储热装置容量均为零。CHP同时产生电能与余热，替代部分独立电供热及储能需求；不同设备的相对费用决定了这一配置。

若仅将电池年化容量费用减半，保持吞吐损耗及其他费用不变，则得到1,365.8 kWh电池容量及9,622.9 kW CHP输入容量，修改费用系数后的年度目标为2,812,698.96美元。独立调度检查表明100个事件均可行，保留的2个紧约束事件块给出投资下界。电池容量费用下降后，储能可替代470.8 kW CHP输入容量。

储能时序作用在逐小时模型中另行分析。4种受控容量配置均保留先前试验方案85%的CHP容量、每kW额定负荷0.4 kW锅炉输入及0.5 kWh储热容量，电池容量分别取每kW额定负荷0、1、2、4 kWh。在36小时联合停电期间，移除中间午夜荷电状态检查点后，各配置的关键负荷缺供电量（MWh）分别由15.10变为15.10、14.17降至12.62、13.24降至10.13以及11.38降至5.18。无电池时两种调度缺供一致；随电池容量增加，跨午夜保留能量使关键负荷供给获得更多调节空间。两类调度均保留电压限值、调压及电容器控制。

![Figure 8](markdown_v6_assets/main/media/Figure_08.png)

**图8. 基于馈线的多事件约束容量规划。**（a）123母线拓扑与8个能源枢纽；（b）匹配投资收敛轨迹；（c）精确分离次数及所选追索块；（d）精确可行审计中的电压分布；（e）36小时联合停电中不同固定储能水平的关键负荷缺供电量；（f）不同固定投资组合的漏检违约数。

先前的1,000事件有功模型固定试验组合审计中，精确调度判定41个事件不可行。全馈线能量下界检出15个，增加分区、连通分量及热平衡条件后检出36个，漏检由26降至5。含电压约束的100事件算例进一步比较4种配置的筛选检出率（表8），联合投资最优组合通过了全部精确检查。

**表8. 4种容量配置下100个事件的3小时电压约束精确审计**

| **容量配置** | **事件数** | **不可行数** | **下界检出数** | **漏检数** |
|:-------------------------|:---------|---------:|------------:|-----------:|
| 先前试验组合 | 100        |              4 |                     2 |          2 |
| 电池1 kWh/kW | 100        |             18 |                     7 |         11 |
| 电池2 kWh/kW | 100        |             16 |                     3 |         13 |
| 联合投资最优组合 | 100        |              0 |                     0 |          0 |

漏检违约数反映解析松弛需要交由精确调度进一步识别的缺供事件数量。命题2及馈线扩展条件保证解析判定违约在相应追索模型下有效。

## 7. 讨论与结论

日尺度实验说明，即使系统整体关键负荷风险满足预算，局部成员仍可能存在供能问题。Net2的10个整体达标但成员不达标日期，均源于复合联络线故障下的孤立成员2。在该成员增加1.053 kW CHP输入容量，成员违约日数由11减至1，其他位置增加相同容量则无此效果。采用解析筛选选择两个日期的方案Y消除了上述10个整体与成员风险不一致的日期，基准成本较Net2增加0.54%。因此，成员供能保障既与设备容量的空间配置有关，也与用于决定该容量的规划时段有关。

能量平衡筛选有助于识别上述关键时段。在358日完整候选集中，相比顺序C&CG，追索块由27个减至2个；相比预排序C&CG，追索块由5个减至2个，精确调用由391次减至358次。在123节点馈线算例中，两种方法分别经过103与98次检查达到相同的投资目标。逐小时储能敏感性分析显示，当电池容量为4 kWh/kW额定负荷时，允许跨午夜能量结转使36小时联合停电的关键负荷缺供电量由11.38 MWh降至5.18 MWh。投资敏感性也表明，降低电池年化容量费用后，基准费用条件下的零储能最优解会发生变化。

本文的供能可行性结论针对所建模的有限候选集。日尺度和馈线算例采用区域时序数据与公开节点额定值，馈线采用平衡等效线性电压模型、连续设备运行及正常运行块年度费用估计。面向具体工程应用，可进一步利用馈线实测数据、分相潮流、当地故障及燃气可用性估计、离散设备和保护模型，以及实际成本与退化数据开展校准；采用逐小时检验可分析3小时投资模型步长内的调度变化。这些扩展不改变成员供能保障这一规划问题，但能进一步完善对应的运行模型。

### 数据与代码可用性

复现资料包含日尺度与馈线模型、候选事件索引、重复计时数据、精确与解析分离程序、优化容量配置、多组合审计、逐小时储能实验及可编辑图稿。补充材料给出对偶割推导、早期全扫描与经济性对照及其他压力测试。

### 生成式人工智能辅助说明

生成式人工智能辅助了语言编辑、图表准备、模型程序实现及计算执行。相应脚本、原始结果和来源数据随复现资料提供，以便独立核验。作者负责审核模型、结果和论文内容，并依据目标期刊要求如实披露辅助使用情况。

## 参考文献

\[1\] Panteli M, Mancarella P. Influence of extreme weather and climate change on the resilience of power systems: Impacts and possible mitigation strategies. Electric Power Systems Research 2015;127:259--270. doi.org/10.1016/j.epsr.2015.06.012

\[2\] Panteli M, Mancarella P, Trakas DN, Kyriakides E, Hatziargyriou N. Metrics and quantification of operational and infrastructure resilience in power systems. IEEE Transactions on Power Systems 2017. doi.org/10.1109/TPWRS.2017.2664141

\[3\] Li Z, Shahidehpour M, Aminifar F, Alabdulwahab A, Al-Turki Y. Networked microgrids for enhancing the power system resilience. Proceedings of the IEEE 2017;105(7). doi.org/10.1109/JPROC.2017.2685558

\[4\] Hirsch A, Parag Y, Guerrero J. Microgrids: A review of technologies, key drivers, and outstanding issues. Renewable and Sustainable Energy Reviews 2018;90:402-411. doi.org/10.1016/j.rser.2018.03.040

\[5\] Mashayekh S, Stadler M, Cardoso G, Heleno M. A mixed integer linear programming approach for optimal DER portfolio, sizing, and placement in multi-energy microgrids. Applied Energy 2017;187:154-168. doi.org/10.1016/j.apenergy.2016.11.020

\[6\] Mashayekh S, Stadler M, Cardoso G, Heleno M, Madathil SC, Nagarajan H, Bent R, Mueller-Stoffels M, Lu X, Wang J. Security-Constrained Design of Isolated Multi-Energy Microgrids. IEEE Transactions on Power Systems 2018;33(3):2452-2462. doi.org/10.1109/tpwrs.2017.2748060

\[7\] Wang Z, Hou H, Zhao B, Zhang L, Shi Y, Xie C. Risk-averse stochastic capacity planning and P2P trading collaborative optimization for multi-energy microgrids considering carbon emission limitations: An asymmetric Nash bargaining approach. Applied Energy 2024;357:122505. doi.org/10.1016/j.apenergy.2023.122505

\[8\] Xu Z, Chen Y, Sang L, Qiu H, Wu Z, Ye H. Resilience-oriented planning for microgrid clusters considering P2P energy trading and extreme events. Applied Energy 2025;388:125560. doi.org/10.1016/j.apenergy.2025.125560

\[9\] Li T, Guo X. Optimal hydrogen-assisted resilient schedule of networked multi-energy microgrids under flexible responsive load and risk analysis. Energy 2026;345:139938. doi.org/10.1016/j.energy.2026.139938

\[10\] Ezzati F, Dong ZS, Lim G, Jiao J. Resilient microgrid planning for socially vulnerable communities. Applied Energy 2026;410:127434. doi.org/10.1016/j.apenergy.2026.127434

\[11\] Zhou Y, Zamzam AS, Bernstein A. Networked microgrid topology reconfiguration to promote fairness in proactive load shedding. Electric Power Systems Research 2026;253:112557. doi.org/10.1016/j.epsr.2025.112557

\[12\] Shen F, Wu Q, Zhao J, Wei W, Hatziargyriou ND, Liu F. Distributed Risk-Limiting Load Restoration in Unbalanced Distribution Systems With Networked Microgrids. IEEE Transactions on Smart Grid 2020;11(6):4574-4586. doi.org/10.1109/tsg.2020.2995099

\[13\] Gholami A, Shekari T, Grijalva S. Proactive Management of Microgrids for Resiliency Enhancement: An Adaptive Robust Approach. IEEE Transactions on Sustainable Energy 2019;10(1):470-480. doi.org/10.1109/tste.2017.2740433

\[14\] Nelson J, Johnson NG, Fahy K, Hansen TA. Statistical development of microgrid resilience during islanding operations. Applied Energy 2020;279:115724. doi.org/10.1016/j.apenergy.2020.115724

\[15\] Mokhtari A, Heydari Tafreshi AM. Operation of Microgrids Under Uncertainty With Critical Loads. IET Generation, Transmission & Distribution 2026;20(1):e70237. doi.org/10.1049/gtd2.70237

\[16\] Cai S, Xie Y, Wu Q, Zhang M, Jin X, Xiang Z. Distributionally robust microgrid formation approach for service restoration under random contingency. IEEE Transactions on Smart Grid 2021;12:4926--4937. doi.org/10.1109/TSG.2021.3095485

\[17\] Pecenak ZK, Stadler M, Mathiesen P, Fahy K, Kleissl J. Robust design of microgrids using a hybrid minimum investment optimization. Applied Energy 2020;276:115400. doi.org/10.1016/j.apenergy.2020.115400

\[18\] Teichgraeber H, Küpper LE, Brandt AR. Designing reliable future energy systems by iteratively including extreme periods in time-series aggregation. Applied Energy 2021;304:117696. doi.org/10.1016/j.apenergy.2021.117696

\[19\] Hilbers AP, Brayshaw DJ, Gandy A. Reducing climate risk in energy system planning: A posteriori time series aggregation for models with storage. Applied Energy 2023;334:120624. doi.org/10.1016/j.apenergy.2022.120624

\[20\] Brown PR, Cole WJ, Mai T. An interregional optimization approach for time series aggregation in continent-scale electricity system models. Energy 2025;324:135830. doi.org/10.1016/j.energy.2025.135830

\[21\] Teichgraeber H, Brandt AR. Clustering methods to find representative periods for the optimization of energy systems: An initial framework and comparison. Applied Energy 2019;239:1283--1293. doi.org/10.1016/j.apenergy.2019.02.012

\[22\] Kotzur L, Markewitz P, Robinius M, Stolten D. Impact of different time series aggregation methods on optimal energy system design. Renewable Energy 2018;117:474--487. doi.org/10.1016/j.renene.2017.10.017

\[23\] Kotzur L, Markewitz P, Robinius M, Stolten D. Time series aggregation for energy system design: Modeling seasonal storage. Applied Energy 2018;213:123--135. doi.org/10.1016/j.apenergy.2018.01.023

\[24\] Benders JF. Partitioning procedures for solving mixed-variables programming problems. Numerische Mathematik 1962;4:238--252.

\[25\] Geoffrion AM. Generalized Benders decomposition. Journal of Optimization Theory and Applications 1972;10:237--260. https://www.anderson.ucla.edu/faculty_pages/art.geoffrion/home/docs/GBD.pdf

\[26\] Rahmaniani R, Crainic TG, Gendreau M, Rei W. The Benders decomposition algorithm: A literature review. European Journal of Operational Research 2017;259:801--817. doi.org/10.1016/j.ejor.2016.12.005

\[27\] Van Slyke RM, Wets R. L-shaped linear programs with applications to optimal control and stochastic programming. SIAM Journal on Applied Mathematics 1969;17:638--663. doi.org/10.1137/0117061

\[28\] Birge JR, Louveaux FV. A multicut algorithm for two-stage stochastic linear programs. European Journal of Operational Research 1988;34:384--392. doi.org/10.1016/0377-2217(88)90159-2

\[29\] Magnanti TL, Wong RT. Accelerating Benders decomposition: Algorithmic enhancement and model selection criteria. Operations Research 1981;29:464--484.

\[30\] Hooker JN, Ottosson G. Logic-based Benders decomposition. Mathematical Programming 2003;96:33--60. doi.org/10.1007/s10107-003-0375-9

\[31\] Codato G, Fischetti M. Combinatorial Benders' cuts for mixed-integer linear programming. Operations Research 2006. doi.org/10.1287/opre.1060.0286

\[32\] Zeng B, Zhao L. Solving two-stage robust optimization problems using a column-and-constraint generation method. Operations Research Letters 2013;41:457--461. doi.org/10.1016/j.orl.2013.05.003

\[33\] Masternak C, Meunier S, Brisset S, Reinbold V. Microgrid sizing and energy management using Benders decomposition algorithm. Sustainable Energy, Grids and Networks 2024;38:101314. doi.org/10.1016/j.segan.2024.101314

\[34\] Pereira MVF, Pinto LMVG. Stochastic optimization of a multireservoir hydroelectric system: A decomposition approach. Water Resources Research 1985;21:779--792. doi.org/10.1029/WR021i006p00779

\[35\] Constante-Flores GE, Conejo AJ. Security-constrained unit commitment: A decomposition approach embodying Kron reduction. European Journal of Operational Research 2024;319:427--441. doi.org/10.1016/j.ejor.2023.06.013

\[36\] Jabr RA. Robust transmission network expansion planning with uncertain renewable generation and loads. IEEE Transactions on Power Systems 2013;28:4558--4567. doi.org/10.1109/TPWRS.2013.2267058

\[37\] Rockafellar RT, Uryasev S. Optimization of conditional value-at-risk. The Journal of Risk 2000;2(3):21-41. doi.org/10.21314/jor.2000.038

\[38\] Rockafellar R, Uryasev S. Conditional value-at-risk for general loss distributions. Journal of Banking & Finance 2002;26(7):1443-1471. doi.org/10.1016/s0378-4266(02)00271-6

\[39\] Artzner P, Delbaen F, Eber J, Heath D. Coherent Measures of Risk. Mathematical Finance 1999;9(3):203-228. doi.org/10.1111/1467-9965.00068

\[40\] Wiese F, Schlecht I, Bunke W, Gerbaulet C, Hirth L, Jahn M, Kunz F, Lorenz C, Mühlenpfordt J, Reimann J, Schill W. Open Power System Data -- Frictionless data for electricity system modelling. Applied Energy 2019;236:401-409. doi.org/10.1016/j.apenergy.2018.11.097

\[41\] OPEN POWER SYSTEM DATA. Data package time series, version 2020-10-06. 2020. doi.org/10.25832/time_series/2020-10-06

\[42\] Kersting WH. Radial distribution test feeders. IEEE Power Engineering Society Winter Meeting 2001;2:908--912. doi.org/10.1109/PESW.2001.916993

\[43\] EPRI. OpenDSS examples, documentation and IEEE distribution test cases. https://opendss.epri.com/ExamplesDocsandTestCases.html (accessed 17 December 2026).

\[44\] Mostafa HAAM. Zonal Energy Management and Optimization System (ZEMOS) for Smart Grid Applications. PhD thesis, University of Waterloo, 2014, Appendix B, Tables B.1--B.3. https://central.bac-lac.gc.ca/.item?app=Library&id=TC-OWTU-8634&oclc_number=892200163&op=pdf

\[45\] Baran ME, Wu FF. Optimal sizing of capacitors placed on a radial distribution system. IEEE Transactions on Power Delivery 1989;4(1):735--743. doi.org/10.1109/61.19266

\[46\] Coelho FCR. Alocação de geração distribuída em sistemas de distribuição de energia elétrica via metaheurística empírica discreta. PhD thesis, Universidade Federal de Juiz de Fora, 2018, IEEE 123-node test-feeder impedances appendix. https://repositorio.ufjf.br/jspui/bitstream/ufjf/6506/1/franciscocarlosrodriguescoelho.pdf

\[47\] US EPA. Catalog of CHP Technologies, Section 2: Reciprocating Internal Combustion Engines. 2017, reference 100-kW plant cost table. https://www.epa.gov/sites/default/files/2015-07/documents/catalog_of_chp_technologies.pdf

\[48\] National Renewable Energy Laboratory (now National Laboratory of the Rockies). Annual Technology Baseline 2024b: Commercial Battery Storage, Table 1 (2022 USD). https://atb.nlr.gov/electricity/2024b/2023/commercial_battery_storage (accessed 17 December 2026).

\[49\] US Energy Information Administration. Electric Power Annual, Table 2.4: Average price of electricity to ultimate customers, 2024 commercial average (12.75 cents/kWh). https://www.eia.gov/electricity/annual/table.php?t=epa_02_04.html (accessed 17 December 2026).

\[50\] US Energy Information Administration. Natural Gas Summary: Average commercial price, 2024 US annual average. https://www.eia.gov/dnav/ng/ng_sum_lsum_a_epg0_pcs_dmcf_a.htm

\[51\] Cardoso G, Brouhard T, DeForest N, Wang D, Heleno M, Kotzur L. Battery aging in multi-energy microgrid design using mixed integer linear programming. Applied Energy 2018;231:1059-1069. doi.org/10.1016/j.apenergy.2018.09.185

\[52\] RTE. Données éCO2mix nationales consolidées et définitives. Open Data Réseaux Énergies (ODRÉ). https://reseaux-energies-rte.opendatasoft.com/explore/dataset/eco2mix-national-cons-def/analyze/ (accessed 17 December 2026).

\[53\] Hu Z, He C, Liu X, et al. A two-stage distributionally robust expansion planning model considering dual-fuel units and tie lines for resilience enhancement of integrated electricity and natural gas distribution systems. Proc CSEE 2025;45(20):8011--8023 (in Chinese). doi.org/10.13334/j.0258-8013.pcsee.240835
