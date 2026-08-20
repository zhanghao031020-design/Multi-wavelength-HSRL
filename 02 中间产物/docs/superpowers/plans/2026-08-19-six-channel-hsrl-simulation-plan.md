# 三波长六通道 HSRL 仿真与 1064 nm 分子通道价值评估计划

## 目标

在理想锁频、无退偏条件下，使用三波长六路信号模拟真实仪器，定量比较 `3β+2α` 与 `3β+3α` 对光学产品和低维微物理产品的影响，并给出 1064 nm 分子通道达到何种 SNR/相对误差后才值得用于反演。

## 已确认的实施决策

- 先做光学量级快速仿真，再做六路原始信号级仿真；
- 使用 Python；
- 第一版使用理想参数化鉴频器，预留实测干涉透过率曲线接口；
- 先做单层/单距离门可识别性，再扩展垂直廓线；
- 有效提升门槛：RMSE 至少下降 10%，且 paired bootstrap 置信区间下界大于 0。

## 固定研究对象

```text
基线光学量：β355, β532, β1064, α355, α532
增强光学量：β355, β532, β1064, α355, α532, α1064
原始信号：每个波长一个混合通道和一个鉴频分子通道，共六路
```

## 正演模型

1. 用细模态+粗模态双峰对数正态体积分布生成状态。
2. 用球形 Mie 理论计算三波长 `αa`、`βa`。
3. 加入 Rayleigh 分子 `αm`、`βm`。
4. 使用鉴频器透过率曲线、`Tm`、`Ta`、相对增益和系统常数生成六路信号。
5. 第一轮理想锁频；第二轮加入中心频率偏差、透过率误差、增益漂移和计数噪声。

## 反演实验臂

### Arm A：无噪声光学可识别性

直接比较 `3β+2α` 与 `3β+3α` 的 Jacobian、Fisher 矩阵、条件数和参数后验宽度。

### Arm B：光学量噪声 Monte Carlo

给各光学量加入分层相对误差，重点扫描 `α1064` 的 10%、20%、30%、50% 相对误差，输出微物理参数 RMSE、偏差、覆盖率和后验宽度。

### Arm C：六路信号噪声仿真

在信号强度层加入泊松噪声、背景噪声、增益误差和鉴频器透过率误差，再分别反演五光学量和六光学量。

### Arm D：交叉反演检查

用离散半径网格上的 VSD+正则化反演替代低维双峰反演，检验 `α1064` 的收益是否依赖于四参数双峰先验。

## 主评价产品

- 细模态体积 `Vf`；
- 粗模态体积 `Vc`；
- 细粗模态体积比 `Vf/Vc`；
- 总有效半径 `reff`；
- 三波长 `α`、`β`、激光雷达比和消光 Ångström 指数。

论文核心微物理产品确定为粗模态体积 `Vc` 和总有效半径 `reff`；`Vf`、`Vf/Vc` 和模态半径作为辅助结果。沙尘保留为等效球形粗模态压力测试，不作为真实非球形沙尘定量反演结论。

复折射率、模态谱宽和完整粒径谱只做敏感性或第二阶段实验，不作为第一阶段的核心成功指标。

## 关键输出

```text
gain(q) = [RMSE_3β+2α(q) - RMSE_3β+3α(q)] / RMSE_3β+2α(q)
```

同时报告后验宽度、覆盖率、Jacobian 条件数、Fisher 最小特征值、多解率和 `α1064` 拒绝更新率。

## 硬件设计直接输出

绘制 `α1064` 相对误差/SNR 与 `Vf`、`Vc`、`Vf/Vc`、`reff` 增益的响应面，得到最低有效 SNR 门槛。该门槛应作为仪器性能指标，而不是预先假定一个固定 SNR。

## 验证边界

卫星过境数据用于比较气溶胶层高度、层结构、后向散射/消光廓线和类型产品；微物理参数的真实误差主要由合成真值和独立地基/原位资料评价，卫星单次过境不作为高度分辨微物理真值。

## 文献锚点

- Müller, Wandinger & Ansmann (1999), *Microphysical particle parameters from multiwavelength lidar measurements*, Applied Optics 38, 2346–2357, DOI: 10.1364/AO.38.002346。
- Veselovskii et al. (2002), *Inversion with regularization for the retrieval of tropospheric aerosol parameters from multiwavelength lidar sounding*, Applied Optics 41, 3685–3699, DOI: 10.1364/AO.41.003685。
- Dubovik & King (2000), *A flexible inversion algorithm for retrieval of aerosol optical properties from Sun and sky radiance measurements*, JGR 105, 20673–20696, DOI: 10.1029/2000JD900282。
- Dubovik et al. (2006), *Application of spheroid models to account for aerosol particle nonsphericity in remote sensing of desert dust*, JGR 111, D11208, DOI: 10.1029/2005JD006619。
