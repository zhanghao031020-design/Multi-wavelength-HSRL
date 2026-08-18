# Retrievals of vertically resolved aerosol microphysical particle parameters with regularization from spaceborne Aerosol and Carbon dioxide Detection Lidar (ACDL)

paper_id: semanticscholar:21d1e12e62ecd16cd9786cfd24f765e2c8aff4f7
tier: T2
source_used: pdf_paper_url_pymupdf
warning: none

## Intro

Aerosols are dispersed particle systems consisting of atmospheric
medium and the solid or liquid particles suspended in the
atmosphere (Mao et al., 2002). Atmospheric aerosols impact the
Earth's radiation budget balance through scattering and absorption
of solar radiation, cooling or warming the Earth-atmosphere system
(IPCC, 2007). Furthermore, aerosols act as cloud condensation
nuclei (CCN) and ice-nucleating particles (INPs) and eventually
evolve into cloud droplets, which indirectly influence cloud albedo
effects. In addition, aerosols–cloud interactions (ACIs) perturb cloud
properties, life cycle and precipitation patterns (Patel et al., 2024).
It is clear that aerosol particles play a vital role in the Earth's energy
balance and climate change. However, aerosols are highly variable
and complex both in time and space, which makes monitoring of
aerosols arduous. Lack of fully determined and known of the
aerosol nature leads aerosol to being one of the largest uncertainties
assessments in climate forcing (IPCC, 2013). The microphysical
properties of the aerosol associated with radiative properties are
needed to accurately assess the impact of aerosols on climate
forcing. Difficulty in achieving the global coverage of aerosol
monitoring with traditional ground-based in situ instruments
measurements, while spaceborne multi-wavelength (MW) lidar is
capable of providing aerosol observations with a continuous spatial
and temporal distribution on a global scale, which is a momentous
and fundamental tool for probing the complex physical processes
and properties of aerosols. The Aerosol and Carbon dioxide
Detection Lidar (ACDL) onboard AEMS (Atmospheric Environment
Monitoring Satellite, also named as DQ-1) gives a novel perspective
on aerosol profile measurements and scientific research with high
accuracy (Chen et al., 2023).
During the past 30 years, numerous studies have attempted to
obtain information on aerosol microphysical properties from MW
lidar. Regularization algorithm performed by generalized cross-
validation was first tried in the Institute for Tropospheric Research
in Leipzig to retrieve aerosol particle size distribution (APSD) from
MW Raman lidar (Müller et al., 1999). The algorithm used
backscatter coefficients at six wavelengths and extinction
coefficients at two wavelengths, which was possible to give reliable

results of aerosol microphysical parameters (AMP). Veselovskii et
al. (2004) used Tikhonov's inversion with regularization to derive
AMP from Mie-Raman lidar, and extended the particle size range to
10 µm, which made the algorithm applicable to large particles.
Besides, averaging the solutions was performed to further stabilize
the inversion results (Veselovskii et al., 2002). In the case of known
refractive index distribution, principal component analysis method
was chosen to retrieve aerosol bulk physical and optical properties
from MW Raman lidar (Donovan and Carswell, 1997). Li et
al. (2023) attempted to reduce the aerosol optical data required for
the algorithm, using 3–4 optical parameters for inversion based on
the principal component analysis. Linear estimation algorithm was
used to estimate aerosol concentration directly from characteristics
measured by MW lidar without deriving the APSD (Veselovskii et
al., 2012).
Among the several algorithms mentioned above, the regularization

## Method

original data nor a priori assumptions about the systematic error.
Thus, the algorithm is widely used and further developed by other
studies. Kolgotin et al. (2023) retrieved microphysical properties of
pollution aerosol with regularization algorithm. The algorithm used
three backscatter coefficients and two extinction coefficients
obtained by NASA Langley Research Center's airborne high-spectral-
Resolution lidar (HSRL-2), and found good agreement between
inversion results and in situ measurements. Significant progress was
also made within the framework of the NASA Aerosol-Clouds-
Ecosystems (ACE) mission, which served as the baseline for the
upcoming Atmospheric Observing System (AOS) mission. Whiteman
et al. (2018) used HSRL-2 simulations to assess the capability of
inversion by regularization for aerosol microphysical retrievals and
highlighted the limitations. Subsequently, Tikhonov Advanced
Regularization Algorithm (TiARA) was proposed, which is an
automated and unsupervised algorithm for the autonomous
retrieval of AMP. The credibility of TiARA was confirmed by
extensive simulation studies (Müller et al., 2019). In parallel, case-
dependent optimized-constraints were proposed to further optimize
regularization. Pérez-Ramírez et al. (2019) demonstrated improved
retrievals of aerosol single scattering albedo and other AMP with
HSRL-2 measurements, and then extended this approach to

simulated spaceborne lidar observations and confirmed its potential
for future satellite missions (Pérez-Ramírez et al., 2020). Wang et
al. (2022) developed a machine learning method for inverting MW
lidar data into AMP and improved the retrieval of fine mode aerosol
particle parameters. Moreover, to address particle shape effects,
Veselovskii et al. (2010) applied non-spherical kernel function for
dust particles, extending the applicability of regularization methods
to more realistic aerosol scenarios.
In this paper, the regularization algorithm is adopted for the first
attempt to directly derive AMP from backscatter signals observed
with spaceborne lidar ACDL. The algorithm inputs optical data
obtained by ACDL consist of vertical profiles of three backscatter
coefficients and three extinction coefficients measured at 532, 1064,
and 1572 nm, and outputs the AMP (effective radius, surface area
concentration and volume concentration). Based on the use of
simulation models to verify the reliability of the algorithm, this
work focuses on the inversion results of microphysical properties of
four typical aerosols detected by ACDL.
The paper is organized as follows. The introduction addresses the
significance for research on APSD and AMP. Section 2 shows the
data sources for the inversion of aerosols and modelling, in
particular the satellite observations from ACDL. Section 3 describes
the algorithmic principles and flow. Section 4 encompasses
simulation inversion, extensive validation efforts and sensitivity
analysis. Case studies of observations of four typical aerosols with
ACDL are discussed in Sect. 5. Finally, Sect. 6 gives a summary.
2 Dataset
2.1 ACDL
AEMS was launched successfully on 16 April 2022, which is a new-
generation satellite including active and passive instruments for
environment monitoring and climate changing. The satellite
provides global comprehensive measurement of carbon dioxide
(CO2), atmospheric clouds and aerosols particles, and has been in
continuous operation for more than three years in a sun-
synchronous orbit at the altitude of 705 km. The ACDL, as the

primary payload onboard AEMS, integrates two lidar sub-systems
into one lidar system and simultaneously outputs single-beam with
double-pulse lasers at three wavelengths (532, 1064, and 1572 nm)
(Chen et al., 2024). One is the high-spectral-resolution lidar (HSRL)
(Dong et al., 2018), which gives vertical profiles measurements of
clouds and aerosols with high accuracy (Liu et al., 2024). The other
is an integrated path differential absorption (IPDA) lidar (Zhu et
al., 2021), which provides all-time and high-accuracy observations
for atmosphere column CO2 (Fan et al., 2024). Table 1 shows the
main parameters of the ACDL system. In previous studies, the
inversion algorithms for processing the echo backscatter signals
collected by the ACDL (Dai et al., 2024) and further obtaining high-
precision aerosol type classification profiles (Hu et al., 2023) have
been described in detail. This paper provides insight into the ability
of ACDL to derive microphysical parameters for the four typical
aerosol types using aerosol extinction coefficient profiles,
backscattering coefficient profiles, and aerosol classification results
from data products measured with ACDL.
Table 1Main parameters of the ACDL system.
[image]
Download Print Version | Download XLSX
2.2 AERONET
The Aerosol Robotic Network (AERONET) is a ground-based aerosol
remote sensing network consisting of globally distributed sun
photometers, which are capable of automatic tracking and
scanning. Generally, the aerosol optical depth (AOD) obtained by
AERONET are used as truth values to assess the accuracy of remote
sensing measurements. In addition, long-term continuous and easily
accessible data on the optical, microphysical and radiative
properties of aerosol are provided for optimization of inversion
algorithms, data assimilation and aerosol monitoring research (Giles
et al., 2019). Based on many years of AERONET radiometer
observations, Dubovik et al. (2002) have given the optical
characteristics for desert dust, biomass burning, urban-industrial,

and marine aerosols. In this paper, the summary of aerosol optical
properties is used in simulation to randomly generate different
types (urban aerosol, dust and marine, biomass burning) of
lognormal aerosol models.
2.3 CALIPSO and LIVAS
Cloud Aerosol Lidar and Infrared Pathfinder Satellite Observation
(CALIPSO) launched successfully on 28 April 2006, which aims to
observe the vertical structure and properties of clouds and
atmospheric aerosols (Hunt et al., 2009). Cloud-Aerosol Lidar with
Orthogonal Polarization (CALIOP) is the primary payload of the
CALIPSO, which emits pulsed laser at two wavelengths (532 and
1064 nm) simultaneously and is operated in 705 km sun-
synchronous polar orbit until the end of the mission in August 2023
(Winker et al., 2009). CALIPSO has proven data processing
solutions and the ability to identify and characterize a wide range
of aerosols (Kim et al., 2018). The CALIPSO aerosol models are
developed based on cluster analysis of the AERONET multiyear
dataset (Omar et al., 2005), using almost simultaneous observations
of physical and optical properties to determine the type of aerosol
(Omar et al., 2009). The model contains six representative aerosol
types, which are biomass burning, polluted dust, polluted
continental, clean continental, marine and dust.
Lidar climatology of Vertical Aerosol Structures (LIVAS) is a 3-D
MW global aerosol and cloud optical database proposed by the
National Observatory of Athens (NOA), the Leibniz Institute for
Tropospheric Research (TROPOS) in Germany, and the Institute of
Methodologies for Environmental Analysis in Italy. Based on
CALIPSO observations and ground-based EARLINET measurements,
the LIVAS provides the average profiles of aerosol optical properties
at five operating wavelengths (355, 532, 1064, 1570, and 2050 
nm), and the average profile of optical properties of clouds at 532 
nm, providing a realistic and reliable environment simulation for
satellite observation missions (Amiridis et al., 2015). The LIVAS
aerosol model consists of six typical aerosol types, namely dust,
polluted dust, clean continental, polluted continental, smoke and
marine.

Four aerosol types (urban, smoke, dust and marine) of the
representative aerosol classification provided by CALIPSO model
and LIVAS model are used in this paper. Subsequently, based on the
APSD, the microphysical parameter, i.e., the effective radius is
calculated to compare the data with the ACDL inversion results and
assess the credibility of the ACDL inversion results.
3 Methodology
Most of the previous studies used the backscattering coefficients at
355, 532, and 1064 nm, and the extinction coefficients at 355 and
532 nm to invert the APSD and AMP, which is also the most
classical combination of the input optical data. However,
considering the operating wavelengths of the ACDL, both the
backscattering coefficients and the extinction coefficients at 532,
1064, and 1572 nm are chosen for the regularization algorithm.
The optical data obtained from lidar are related to the
microphysical properties by Fredholm integral equations of the first
kind in the following form:
(1) g i ( λ ) = ∫ r min r max K i r , m , λ v ( r ) dr ,
where gi(λ) is the optical data at the different operating
wavelengths λ, i denotes aerosol backscattering coefficient (β) and
extinction coefficient (α). r is the particles radius. The upper limit of
integration of Eq. (1) is determined by rmax, and the lower limit of
the integration is determined by rmin. v(r) describes the volume
concentration of aerosol particles per radius interval dr. Ki(r,m,λ)
 represents the volume kernel function for backscatter or
extinction, which depend on the particle radius r, the complex
refractive index m, and the incident wavelength λ. In case the
particles are assumed to be spherical, the kernel function can be
calculated from the Mie theory.
Further information about the aerosol effective radius, volume
concentration and surface area concentration can be derived from
the volume concentration distribution. Nevertheless, the volume
cannot be solved analytically from the optical data, which will lead

to ill-posed problem. Therefore, regularization algorithm is
proposed here. The main processes are described below.
The solution of the Eq. (1) can be approximated by a linear
superposition of base functions as follows:
(2) v ( r ) = ∑ j ω j B j + ε ,
where ωj are weight factors. Bj are base functions and B-spline
functions of first degree are chosen here. ε represents the
mathematical error due to approximation. The subscript j marks the
different base functions and weight factors, which is numerically
equal to the total number of optical data. According to Eqs. (1)
and (2), the optical data can be written as:
(3) g i = ∑ j A i j ( m ) ω j + ε ,
where kernel function matrix Aij is calculated from the respective
kernel function and the base function:
(4) A i j = ∫ r min r max K i r , m B j ( r ) dr .
By representing the optical data g, the weighting factors ω as
vectors, the weight factor matrix can be derived as:
(5) ω = A T A + γ H - 1 A T g ,
where A is weight matrix, AT is the transposed matrix of weight
matrix. γ denotes Lagrange multiplier, which determined by
generalized cross-validation. H represents the smoothness matrix.
Substituting the solution of Eq. (5) into Eq. (2) and then linearly
superimposing it with the base functions allows ultimate
reconstruction of the aerosol volume concentration distribution.
Both the complex refractive index and the particle radius of aerosols

have a significant effect on optical properties. While the complex
refractive index in the actual atmosphere is difficult to obtain, and
the stand-alone lidar inversion is sensitive to the assumed complex
refractive index. Thus, this work does not assume complex
refractive index to a single value for inversion, but adopt all
possible complex refractive index (for real parts of the refractive
index, values of 1.3–1.6 are used, and for the imaginary part, values
of 0.001–0.2 are chosen) to retrieve distributions. This process leads
to extensive inversion results, however not all of them are expected
and acceptable. Results containing negative values are first
excluded, due to the non-negative nature of the volume
concentration distribution. And then selected the acceptable
solutions by the method described as Eq. (6), this procedure has
been widely used in previous studies (Veselovskii et al., 2002; Di et
al., 2018; Yan et al., 2019):
(6) ρ = 1 M ∑ p g p - K p v ( r ) g p ,
where M is numerically equal to the total amount of optical data.
The subscript p marks the input optical data and the kernel
functions. Optical data are derived again from the volumetric
concentration distribution obtained by inversion, which is needed
to calculate the average relative error (ARE) with the optical data
from lidar measurements. An average of a large number solutions
near the minimum ARE should be regarded as the final solution.
The average process avoids under fitting problem associated with a
particular individual solution, which is expressed as follows:
(7) v mean = 1 N ∑ k = 1 N v k ( r ) ,
where N denotes the number of solutions, and vmean indicates the
final volume concentration distribution after averaging. The
effective radius, surface area concentration and volume
concentration of the aerosol can be further revealed from vmean
which is calculated as follows:
(8)reff=∫vmean(r)dr∫vmeanrrdr,(9)St=3∫vmean(r)rdr,

(10)Vt=∫vmean(r)dr.
4 Simulation
4.1 Lognormal aerosol size distribution
As the acceleration of industrialization pace, APSD becomes more
complex and diverse. Numerous studies have shown that the
lognormal distribution, especially the bimodal lognormal
distribution, better describes the aerosol scale distribution. The
lognormal distribution can be expressed as:
(11) d v ( r ) d ln r = ∑ δ C V , δ 2 π σ δ exp - ln r - ln r V , δ 2 2 σ
δ ,
where subscript δ indicates the number of aerosol modes. CV,δ
stands for the particle volume concentration of the δ mode (fine
mode and coarse mode). σδ is the standard deviation, and rV,δ is the
median radius. Aerosol simulation is developed in order to verify
the feasibility and assess the accuracy of the algorithm. Aerosols are
generally classified into four typical categories (urban industrial
aerosol, biomass burning aerosol, desert dust blown into the
atmosphere, and marine aerosol) associated with different sources
and emission mechanisms. In this paper, the marine aerosols are
simulated together with dust aerosols, both dominated by coarse
modes. Assuming the particles are spherical, aerosol models are
defined as urban aerosol, dust and marine, biomass burning with
unimodal and bimodal lognormal distribution. The simulation
parameters are shown in Table 2.
Table 2Parameters of lognormal distribution for urban aerosol, dust
and marine, and biomass burning.

[image]
Download Print Version | Download XLSX
Through the regularization process described in the previous
section, the APSD can be reconstructed as Fig. 1. The green solid
line represents the given distribution based on the Table 1 and the
tangerine dash line represents the retrieved distribution.
[image]
Figure 1Retrieved APSD for urban aerosol (a, d), dust and
marine (b, e), and biomass burning (c, f).
Download
As can be seen in Fig. 1, the algorithm is capable to reconstruct the
volume concentration distribution of the aerosol with acceptable
results. The inversion APSD has good consistency with the given
unimodal lognormal distribution. For bimodal lognormal
distribution aerosol models, oscillation occurs at the edge of the
inversion radius interval (d), which is due to insufficient optical
data input. Furthermore, the inversion results of the APSD are more
stable for dust and marine (e), where coarse mode particles are the
dominant form, than for urban aerosol (d) and biomass burning (f)
dominated by fine mode. The enhancement can be attributed to the
introduction of 1572 nm into the wavelength combination selected
for regularization, which has a peak extinction efficiency that
corresponds to an aerosol particle sensitivity radius of
approximately 1–2 µm. This facilitates the acquisition of more
microphysical properties of aerosols dominated by coarse mode and
is advantageous in the APSD inversion.
4.2 AMP inversion
Based on the Eqs. (8)–(10), the AMP such as effective radius,
surface area concentration, and volume concentration can be
derived from the retrieved distribution and given distribution,
respectively. The relative error between actual and inverse AMP can
now be calculated. A substantial number of models are generated at

random in accordance with the parameters set forth in Table 1.
Figure 2 illustrates the degree of discrepancy between the initial
and retrieved values for the AMP results across the three aerosol
models. Each model comprises 10 unimodal distributions and 14
sets of bimodal distributions.
[image]
Figure 2AMP error statistics for simulations of three aerosol
modals. The statistical data for the unimodal distribution are
presented on the left side, and the bimodal distribution are shown
on the right.
Download
The inversion errors for effective radius (a, b), surface area
concentration (c, d), and volume concentration (e, f) are shown in
Fig. 2. The effective radius inversion error for unimodal distribution
aerosols is the lowest (a), basically staying below 15 %. The
effective radius of the bimodal distribution modals inversion is
characterised by an error below 18 % for urban aerosol, essentially
below ∼ 30 % for dusty and marine, and no more than 35 % for
biomass burning with bimodal distribution (b). It can be seen that
the inversion errors for the unimodal distributions are, in general,
lower than those for the bimodal distributions. This same pattern is
demonstrated in the error statistics for the surface-area
concentration and the volume concentration. The maximum
permissible errors for surface area concentration inversion are 30 %
for unimodal aerosols (c) and are basically below 35 % for bimodal
distributions (d). The errors in the derived volume concentration for
aerosols with unimodal distribution do not exceed 35 % (e).
Although the errors of bimodal volume concentration can reach
near the 60 %, the 92 % of which are controlled below 40 % (f). For
the bimodal distribution, variation of the scattering properties
become more complicated and the inversion becomes more ill-
posed. It is difficult to perform stable retrieval with a few kernels
function (equal to the number of the input optical data at different
wavelengths and the base function) due to insufficient optical
constraints, because they overlap in radius range, which makes
separate the fine and coarse mode hard. Regularization stabilizes
the solution but tends to smooth the peaks and influence the mode

width of the reconstructed bimodal distribution near the retrieval
radius edge (as shown in Fig. 1). Analysing the algorithm in terms
of its mathematical principles, the process of regularization employs
a finite number of discrete base functions, each carrying a distinct
weighting factor, to approximate the original distribution curve
through superposition. Thus, in the case of an equivalent number of
base functions, the reconstruction results of the bimodal
distribution show more differences from the original APSD, and
leads to an increased inversion errors for AMP calculated based on
Eqs. (8)–(10). Besides, for both the unimodal and the bimodal
distribution, the errors for volume concentration are slight larger
than the errors for effective radius as shown in Fig. 2, among the
AMP, volume concentration is a direct integral of APSD (Eq. 10)
and the effective radius is a ratio of integrals (Eq. 8). Thus, the
small reconstructed distribution errors will be accumulated, and the
inversion error for the volume concentration will be larger than
effective radius. This behaviour has consistency with the results
reported by Di et al. (2018).
4.3 Sensitivity analysis
Spaceborne lidar is a complex detection system, and two main
unavoidable uncertainties are inherent to its detection process. The
first is the random error caused by the generation of scattering
noise, thermal noise, and other forms of noise during the operation
of photodetectors. Secondly, defective optics, non-linearities in
photodetectors and inaccurate calibration may 
