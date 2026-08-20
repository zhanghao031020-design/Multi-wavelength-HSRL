# 2026-08-19 组会周报：三波长 HSRL 与 1064 nm 分子通道

## 1. 本周工作概括

本周围绕 355、532、1064 nm 三波长 HSRL，完成了研究问题聚焦、国内外进展梳理、第一阶段对照实验设计，以及 1064 nm 分子通道边际价值评价框架的初步设计。

1. 明确第一阶段只比较 `3β+2α` 与 `3β+3α`：固定 β355、β532、β1064、α355、α532，仅考察新增 α1064 的贡献，暂不引入退偏。
2. 区分了六路接收信号与六个反演光学量。仪器直接获得的是三个波长各自的混合通道和分子通道强度，经过标定和 HSRL 光学反演后才形成 `3β+3α`。
3. 将第一阶段目标产品限定为 α1064、1064 nm 激光雷达比、长波消光 Ångström 指数/曲率，以及粗模态体积、细粗模态比和有效半径等低维微物理量。
4. 形成 RCCV-HSRL 初步框架：在冻结正演模型、先验和基线反演器的条件下，评价 α1064 对不同产品和高度的条件边际价值，并识别其有效、冗余或可能引入偏差的场景。
5. 规划四个最小实验组：`3β+2α` 基线、无条件 `3β+3α`、普通信息量门控、RCCV-HSRL 风险门控。

## 2. 多波长 HSRL 发展到什么程度

### 2.1 基础阶段：HSRL 已实现消光与后向散射独立反演

HSRL 的基础思想是利用气溶胶窄带谱与空气分子多普勒展宽谱的差异，将粒子和分子散射贡献分开，由此在较少依赖预设激光雷达比的条件下独立反演气溶胶消光和后向散射。Shipley 等（1983）系统给出了 HSRL 理论与仪器基础。

### 2.2 成熟代表：NASA HSRL-2 已实现标准 `3β+2α`

NASA Langley 的机载 HSRL-2 是当前与本项目最直接相关的成熟基准。Müller 等（2014）明确报告：

- β355、β532、β1064；
- α355、α532；
- 即标准 `3β+2α` 配置；
- 并已用于烟霾/城市污染层的垂直光学与微物理反演；
- 反演有效半径约 0.2 μm，与同机原位观测取得较好一致。

这说明 `3β+2α` 已经从理论信息量研究进入机载实测、微物理反演和独立验证阶段，也是评价新增 α1064 时最合理的基线。

### 2.3 微物理反演：`3β+2α` 已成为经典输入，但反演仍受病态性制约

多波长激光雷达微物理反演通常以三个后向散射系数和两个消光系数为输入，通过正则化、查找表、后验采样或统计学习估计粒径和浓度参数。Müller 等（1999）和 Veselovskii 等（2002）奠定了多波长消光—后向散射正则化反演的基础；Chemyakin 等（2014）进一步给出了面向多波长 HSRL/Raman lidar 的自动化反演方法。

现阶段的共识是：`3β+2α` 能约束有效半径、表面积/体积浓度等低维产品，但对双峰粒径谱、复折射率、非球形粒子和混合气溶胶仍然存在多解性，结果也容易受到先验和散射模型影响。因此更准确的表述是“改善给定参数化下的可识别性”，而不是彻底消除反演病态性。

### 2.4 前沿阶段：空间多波长 `3β+3α` 已出现，但波长组合不同

ACDL/DQ-1 已把多波长 HSRL 推进到星载观测。Dai 等（2024）介绍了 ACDL/DQ-1 的气溶胶和云光学反演链路。Bi 等（2025）进一步采用 532、1064、1572 nm 的三组后向散射与消光，即 `3β+3α`，开展垂直微物理反演：

- 单峰气溶胶模拟中，有效半径误差控制在约 15%，表面积浓度约 30%，体积浓度约 35%；
- 双峰情况下误差明显增大，有效半径约 18%–35%，体积浓度最高约 60%；
- 1572 nm 长波信息显著改善粗模态反演。

这一结果证明“第三个长波消光量能够增加粗粒子信息”具有现实依据，但它采用的是 532/1064/1572 nm，并没有隔离标准 355/532/1064 系统中单独新增 α1064 的净贡献。因此，它既是本项目的重要支撑，也是本项目仍有研究空间的原因。

### 2.5 对本项目技术位置的判断

当前研究前沿可以概括为：

| 层级 | 当前进展 | 与本项目关系 |
|---|---|---|
| 单/双波长 HSRL 光学反演 | 技术成熟，已有地基、机载和星载应用 | 提供信号分离和标定基础 |
| 355/532/1064 `3β+2α` | HSRL-2 已完成机载实测和微物理验证 | 本项目的直接基线 |
| 多波长 `3β+3α` | ACDL 已在 532/1064/1572 nm 开展星载反演 | 证明第三消光和长波约束具有潜力 |
| 355/532/1064 全三波长分子通道 | 公开文献中尚未形成像 HSRL-2 那样广泛使用的标准配置 | 本项目的硬件特色与论文切入点 |
| α1064 的独立边际价值 | 现有研究多比较完整系统，较少冻结 `3β+2α` 后只揭示 α1064 | 本项目最清晰的科学问题 |

这里的“多波长高光谱分辨率”指多个离散激光波长分别采用高光谱分辨鉴频，并不是连续波段的成像高光谱仪。

## 3. 本项目可形成的文献驱动结论

1. `3β+2α` 是成熟且有实测依据的多波长微物理反演基线，而不是人为设置的弱基线。
2. 已有 `3β+3α` 研究支持长波消光改善粗模态约束的科学假设，但尚不能直接回答 α1064 在 355/532/1064 系统中的独立贡献。
3. 本项目最合适的论文问题是：在正演模型、先验、反演器及 β1064 均保持一致时，α1064 在什么 SNR、气溶胶类型和产品上带来稳定增益。
4. 预期提升最大的产品是粗模态体积、细粗模态比、有效半径、1064 nm 激光雷达比和长波消光谱曲率；复折射率和自由粒径谱暂不作为第一阶段主要成功指标。
5. 论文应同时报告 α1064 有效、冗余和负贡献区域，以产品级、场景级边际价值图支撑 1064 nm 分子通道的硬件意义。

## 4. 组会口头汇报稿

> 这周我进一步梳理了多波长 HSRL 的国内外进展。目前 HSRL 对消光和后向散射的独立反演已经比较成熟，NASA 的 HSRL-2 已经实现 355、532、1064 nm 三波长后向散射和 355、532 nm 两波长消光，也就是经典的 `3β+2α`，并完成了机载实测和有效半径等微物理参数验证。
>
> 更前沿的工作中，星载 ACDL 已经使用 532、1064、1572 nm 的 `3β+3α` 做微物理反演，结果表明第三个长波消光量对粗模态反演有明显帮助。但是它的波长组合与我们的系统不同，而且没有单独隔离 α1064 的贡献。
>
> 因此，我们这周把研究问题进一步收敛为：固定 `3β+2α` 的正演模型、先验和反演算法，仅增加 α1064，系统评价它在什么气溶胶状态、SNR、产品和高度上真正有价值。第一阶段先不加退偏，重点比较 `3β+2α` 和 `3β+3α` 对粗模态体积、细粗模态比和有效半径的影响，同时从六路信号层加入鉴频器透过率和噪声，避免只在理想光学量层面高估通道作用。

## 5. 参考文献

1. Shipley, S. T., et al. (1983). High spectral resolution lidar to measure optical scattering properties of atmospheric aerosols: 1. Theory and instrumentation. *Applied Optics*, 22, 3716–3724. https://doi.org/10.1364/AO.22.003716
2. Müller, D., et al. (1999). Microphysical particle parameters from extinction and backscatter lidar data by inversion with regularization: theory. *Applied Optics*, 38, 2346–2357. https://doi.org/10.1364/AO.38.002346
3. Veselovskii, I., et al. (2002). Inversion with regularization for the retrieval of tropospheric aerosol parameters from multiwavelength lidar sounding. *Applied Optics*, 41, 3685–3699. https://doi.org/10.1364/AO.41.003685
4. Müller, D., et al. (2014). Airborne Multiwavelength High Spectral Resolution Lidar (HSRL-2) observations during TCAP 2012: vertical profiles of optical and microphysical properties of a smoke/urban haze plume over the northeastern coast of the US. *Atmospheric Measurement Techniques*, 7, 3487–3496. https://doi.org/10.5194/amt-7-3487-2014
5. Chemyakin, E., et al. (2014). Arrange and average algorithm for the retrieval of aerosol parameters from multiwavelength high-spectral-resolution lidar/Raman lidar data. *Applied Optics*, 53, 7252–7266. https://doi.org/10.1364/AO.53.007252
6. Burton, S. P., et al. (2012). Aerosol classification using airborne High Spectral Resolution Lidar measurements—methodology and examples. *Atmospheric Measurement Techniques*, 5, 73–98. https://doi.org/10.5194/amt-5-73-2012
7. Dai, G., et al. (2024). Aerosol and cloud data processing and optical property retrieval algorithms for the spaceborne ACDL/DQ-1. *Atmospheric Measurement Techniques*, 17, 1879–1900. https://doi.org/10.5194/amt-17-1879-2024
8. Bi, Z., et al. (2025). Retrievals of vertically resolved aerosol microphysical particle parameters with regularization from spaceborne Aerosol and Carbon dioxide Detection Lidar (ACDL). *Atmospheric Measurement Techniques*, 18, 7565–7580. https://doi.org/10.5194/amt-18-7565-2025

