# HSRL反演器知识：从原始回波到最终产品

**适用系统：** 355、532、1064 nm 三波长；每个波长一个混合通道和一个鉴频通道，共六路回波强度廓线。  
**报告日期：** 2026-08-20

## 1. 反演器到底分几层

你的仪器直接测量的是六路信号强度，不是直接测量三组后向散射和三组消光。完整处理链为：

    六路原始回波计数
      -> 背景、死时间、能量、距离和重叠校正
      -> 鉴频器透过率和通道增益标定
      -> HSRL光学反演
      -> beta_a(355,532,1064) 和 alpha_a(355,532,1064)
      -> 激光雷达比、Angstrom指数、层光学厚度
      -> 微物理反演
      -> 粗模态体积、有效半径、体积粒径分布
      -> 可选RCCV-HSRL通道价值门控

必须区分三类算法：

| 层次 | 输入 | 输出 | 作用 |
|---|---|---|---|
| HSRL光学反演器 | 六路信号 | beta_a、alpha_a | 分离分子和气溶胶贡献 |
| 微物理反演器 | 多波长 beta_a、alpha_a | 粒径、体积、有效半径 | 估计粒子性质 |
| RCCV-HSRL | 有/无 alpha1064 的结果和误差 | 使用或拒绝alpha1064 | 评价通道边际价值 |

RCCV-HSRL不是HSRL光学方程，也不是现成软件包，而是包在前两个反演器外面的产品级通道价值评估层。

## 2. 六路观测和符号

对波长 lambda 和距离 r：

| 符号 | 含义 |
|---|---|
| PC_lambda(r) | 混合通道信号，鉴频器前的总散射信号 |
| PF_lambda(r) | 鉴频通道信号，经过干涉型鉴频器 |
| beta_m | 分子后向散射系数 |
| beta_a | 气溶胶后向散射系数 |
| alpha_m | 分子消光系数 |
| alpha_a | 气溶胶消光系数 |
| Tm | 鉴频器对分子谱的有效透过率 |
| Ta | 鉴频器对气溶胶谱的有效透过率 |
| O(r) | 发射接收几何重叠因子 |
| K | 系统常数，含能量、口径、效率和增益 |

鉴频通道不应默认等于纯分子通道。干涉鉴频器一般只使分子宽谱和气溶胶窄谱具有不同透过率，Ta通常不为零。

## 3. 数据产品层级

### L0：原始数据

至少保存时间、距离门、六路原始计数、激光能量、脉冲数、探测器模式、背景区间、温度压力资料、锁频状态、鉴频器曲线版本和标定状态ID。

### L1：校正信号

完成背景、死时间、能量、距离平方、重叠和通道拼接校正，仍保持信号量。

### L2：光学产品

输出 beta_a,355、beta_a,532、beta_a,1064、alpha_a,355、alpha_a,532、alpha_a,1064，以及误差和质量标志。

### L3：最终研究产品

包括三波长激光雷达比、消光和后向散射Angstrom指数、谱曲率、层光学厚度、粗模态体积、细粗模态比、有效半径和体积粒径分布。

## 4. 原始回波预处理

### 4.1 时间和距离配准

校正发射触发延迟、电子学固定延迟、不同采样率、脉冲积累窗口和波长间发射时差。六路信号必须映射到同一距离网格；一个距离门错位就可能在气溶胶层边缘制造假结构。

### 4.2 背景扣除

对每个通道估计背景 B：

    P1(r) = P_raw(r) - B

保存背景区间、背景均值和背景方差。1064 nm弱分子信号的背景误差可能是主要限制。

### 4.3 探测器校正

光子计数数据要校正死时间、饱和和后脉冲；模拟数据要校正零点、增益非线性和ADC饱和。接近饱和区时应设置无效标志，不能完全依赖公式修正。

### 4.4 激光能量、距离和重叠

能量归一化：

    P_E = P1 / E_lambda

距离平方和重叠校正：

    X(r) = r^2 * P_E(r) / O(r)

重叠未完成的高度不能直接用于高精度消光反演。混合和鉴频通道即使共用望远镜，也要检查各自重叠因子是否相同。

### 4.5 质量控制

在平滑之前标记云、饱和、低SNR、完全衰减、重叠未完成、锁频异常和背景估计失败。不要先平滑再做质量控制，否则坏点会扩散到相邻高度。

## 5. 分子模型和鉴频器透过率

分子数密度由 N(r) = p(r) / (k T(r)) 得到。结合Rayleigh散射截面、King修正和波长，计算 beta_m 和 alpha_m。优先使用同址探空，其次使用再分析资料，标准大气只用于初步仿真。

干涉透过率曲线记为 H_lambda(nu)。有效分子透过率是谱卷积：

    Tm = integral[H_lambda(nu) * Sm_lambda(nu)] dnu / integral[Sm_lambda(nu)] dnu

有效气溶胶透过率为：

    Ta = integral[H_lambda(nu) * Sa_lambda(nu)] dnu / integral[Sa_lambda(nu)] dnu

Sm是分子Rayleigh-Brillouin谱，Sa是激光和米散射谱。第一版仿真采用理想锁频，即透过率谷值与米散射中心完全对准；后续把曲线平移 Delta_nu，扫描锁频误差。

## 6. HSRL双通道信号方程

忽略多次散射时，混合通道可写为：

    PC = KC * O / r^2 * (beta_a + beta_m) * exp[-2 integral(alpha_a + alpha_m) dr]

鉴频通道可写为：

    PF = KF * O / r^2 * (Ta * beta_a + Tm * beta_m) * exp[-2 integral(alpha_a + alpha_m) dr]

两通道共享大气双程透过率，不同之处是分子和气溶胶在鉴频器后的权重不同。

## 7. 从双通道信号反演后向散射

先建立增益校正后的通道比：

    q(r) = PF(r) / PC(r) * KC/KF * OC(r)/OF(r)

定义后向散射比 R = (beta_a + beta_m) / beta_m。则：

    q = Ta + (Tm - Ta) / R
    R = (Tm - Ta) / (q - Ta)
    beta_a = (R - 1) * beta_m

这一步对 q - Ta 很敏感。若1064 nm分子信号弱，q的噪声会显著放大。必须传播Tm、Ta、增益、背景和计数噪声，而不能只给一个经验SNR。

## 8. 从混合信号反演消光

得到总后向散射 beta_tot = beta_a + beta_m 后，构造：

    Y(r) = PC(r) * r^2 / [O(r) * beta_tot(r)]

在系统常数与距离无关的条件下：

    alpha_tot(r) = -0.5 * d[ln Y(r)]/dr
    alpha_a(r) = alpha_tot(r) - alpha_m(r)

因为消光来自对数信号的距离导数，噪声会被放大。实际实现要采用滑动窗口拟合、Savitzky-Golay导数、Tikhonov正则化导数或最优估计，不能直接逐点差分。输出还要报告有效垂直分辨率和误差协方差。

推荐的正则化形式为：

    J(a) = ||W [y - G a]||^2 + lambda^2 ||L a||^2

其中a是离散消光廓线，G是累积积分算子，W由观测协方差决定，L是一阶或二阶平滑算子。lambda可由L-curve、GCV或交叉验证规则选择。

现代替代方法是最优估计：

    J(x) = [y-F(x)]T Se^-1 [y-F(x)] + [x-xa]T Sa^-1 [x-xa]

它可以统一表达观测误差、先验、垂直相关和后验误差，但后验变窄不代表真实误差必然变小。

## 9. 三波长光学产品

完整增强向量为：

    y6 = [beta355, beta532, beta1064, alpha355, alpha532, alpha1064]

研究基线为：

    y5 = [beta355, beta532, beta1064, alpha355, alpha532]

激光雷达比：

    S_lambda = alpha_a(lambda) / beta_a(lambda)

消光Angstrom指数：

    AE(lambda1,lambda2) = -ln[alpha(lambda1)/alpha(lambda2)] / ln(lambda1/lambda2)

加入alpha1064后，可以直接得到532到1064 nm的消光Angstrom指数和长波谱曲率。低消光或低SNR处必须给出检测限和不确定度。

## 10. 从光学量到微物理产品

### 10.1 主流双峰反演

第一阶段采用细模态和粗模态双峰对数正态体积粒径分布，主状态向量为：

    x = [ln(Vf), ln(Vc), ln(rv_f), ln(rv_c)]

通过球形Mie模型计算三波长alpha和beta，并用加权非线性最小二乘或贝叶斯反演拟合：

    J(x) = [y-F(x)]T R^-1 [y-F(x)] + [x-xa]T Sa^-1 [x-xa]

第一阶段固定或外层扰动谱宽和复折射率，避免六个光学量同时自由反演太多参数。核心产品是粗模态体积 Vc 和总有效半径 reff；Vf、细粗体积比和模态半径为辅助结果。

### 10.2 离散VSD正则化交叉检查

在半径网格上直接反演体积粒径分布：

    y = K x + epsilon
    x_hat = argmin ||R^-1/2(Kx-y)||^2 + lambda^2 ||Lx||^2

并施加 x >= 0。由于观测只有五或六个而半径格点可能有二十至四十个，需要正则化。这条路线用于检查双峰低维参数化是否人为制造alpha1064的增益。

## 11. 严格比较3beta+2alpha和3beta+3alpha

公平比较必须固定相同真值、相同beta1064、相同Mie核、相同先验和正则化、相同其他通道噪声。唯一主要差别是是否加入alpha1064。

对产品q定义：

    Gain(q) = [RMSE_5(q) - RMSE_6(q)] / RMSE_5(q)

同时报告RMSE、bias、覆盖率、后验宽度、Jacobian奇异值、Fisher矩阵最小特征值、条件数、多解率和有效样本量。

项目已确定的有效提升标准：目标产品RMSE至少下降10%，paired bootstrap置信区间下界大于0，且覆盖率不明显恶化。

建议扫描alpha1064相对误差5%、10%、15%、20%、30%、40%、50%、70%，先在光学量层求门槛，再传播回六路信号，得到所需计数SNR、背景、Tm/Ta和平均时间。

## 12. 不确定度和质量控制

随机误差包括光子计数、模拟电子噪声、背景、激光能量和有限平均；系统误差包括通道增益、Tm/Ta、锁频偏差、激光线宽、重叠、死时间、温压廓线、多次散射和散射模型失配。

建议使用Jacobain局部传播、Monte Carlo联合抽样和贝叶斯后验三种方法。六路信号共享激光能量、标定和大气路径，误差一般相关，不能把六个光学量当作独立观测。

## 13. RCCV-HSRL的位置

RCCV-HSRL在HSRL光学反演器和微物理反演器之后工作。对产品q和高度z比较不使用与使用alpha1064的成对平方损失：

    DeltaR_m(q,z) = E_m[(q-a0)^2 - (q-a1)^2 | y0]
    DeltaR_robust(q,z) = min_m DeltaR_m(q,z)

只有最差风险改善可靠为正，才发布alpha1064增强结果；否则保留基线。它只有在低SNR、锁频误差或模型失配可能让alpha1064产生负收益时才体现方法价值。

## 14. 推荐软件模块

    io.py                 原始数据与元数据
    preprocessing.py      背景、死时间、能量、距离、重叠
    atmosphere.py         温压、Rayleigh、分子频谱
    filter_model.py       干涉透过率、Tm、Ta、锁频
    calibration.py        相对增益和系统状态
    optical_retrieval.py  beta_a和alpha_a
    uncertainty.py        协方差和Monte Carlo
    optical_products.py   激光雷达比、AE、层产品
    mie_forward.py        Mie正演核
    bimodal_retrieval.py  双峰微物理反演
    vsd_retrieval.py      离散VSD正则化
    rccv.py               通道价值门控
    validation.py         合成真值和星载验证

## 15. 推荐文献

1. Shipley et al. (1983), High spectral resolution lidar to measure optical scattering properties of atmospheric aerosols. 1: Theory and instrumentation, Applied Optics 22, 3716-3724. DOI: 10.1364/AO.22.003716。
2. Hair et al. (2008), Airborne High Spectral Resolution Lidar for profiling aerosol optical properties, Applied Optics 47, 6734-6752. DOI: 10.1364/AO.47.006734。
3. Esselborn et al. (2008), Airborne high spectral resolution lidar for measuring aerosol extinction and backscatter coefficients, Applied Optics 47, 346-358. DOI: 10.1364/AO.47.000346。
4. Nishizawa et al. (2008), Algorithm to Retrieve Aerosol Optical Properties From High-Spectral-Resolution Lidar and Polarization Mie-Scattering Lidar Measurements, IEEE TGRS 46. DOI: 10.1109/TGRS.2008.2000797。
5. Bucholtz (1995), Rayleigh-scattering calculations for the terrestrial atmosphere, Applied Optics 34, 2765-2773. DOI: 10.1364/AO.34.002765。
6. Müller, Wandinger and Ansmann (1999), Microphysical particle parameters from multiwavelength lidar measurements, Applied Optics 38, 2346-2357. DOI: 10.1364/AO.38.002346。
7. Veselovskii et al. (2002), Inversion with regularization for the retrieval of tropospheric aerosol parameters from multiwavelength lidar sounding, Applied Optics 41, 3685-3699. DOI: 10.1364/AO.41.003685。
8. Dubovik and King (2000), A flexible inversion algorithm for retrieval of aerosol optical properties from Sun and sky radiance measurements, JGR 105, 20673-20696. DOI: 10.1029/2000JD900282。
9. Dubovik et al. (2006), Application of spheroid models to account for aerosol particle nonsphericity in remote sensing of desert dust, JGR 111, D11208. DOI: 10.1029/2005JD006619。
10. Mamun and Müller (2017), Retrieval of intensive aerosol microphysical parameters from multiwavelength Raman/HSRL lidar: feasibility study with artificial neural networks, AMT 10, 2139-2153. DOI: 10.5194/amt-10-2139-2017。
11. Burton, Hair and Hostetler (2025), Aerosol extinction and backscatter Optimal Estimation retrieval for High Spectral Resolution Lidar, AMT 18, 6527-6557. DOI: 10.5194/amt-18-6527-2025。
12. Burton et al. (2010), Using airborne high spectral resolution lidar data to evaluate combined active plus passive retrievals of aerosol extinction profiles, JGR Atmospheres 115. DOI: 10.1029/2009JD012130。

推荐阅读顺序：Shipley 1983 -> Hair/Esselborn 2008 -> Burton 2025 -> Müller 1999 -> Veselovskii 2002 -> Mamun 2017 -> Dubovik 2006。

## 16. 本项目实施路线

1. 用理想锁频和双峰Mie正演生成真值。
2. 只在光学量层比较3beta+2alpha和3beta+3alpha。
3. 以粗模态体积和有效半径为核心评价产品。
4. 扫描alpha1064有效误差，得到最低SNR门槛。
5. 用六路信号方程把门槛映射到1064分子通道计数和背景要求。
6. 用离散VSD正则化检查结果是否依赖双峰先验。
7. 加入垂直廓线、锁频偏差、增益漂移和真实透过率曲线。
8. 最后实现RCCV-HSRL，并用合成真值和卫星过境资料验证。

准确的论文主张应是：在声明的鉴频器精度、信号SNR和模型假设下，三波长六通道HSRL能够改善特定粗模态相关产品的可识别性和反演精度；提升幅度必须由仿真和实测共同确定，不能预先宣称所有产品都会提升。
