# Retrieval of microphysical properties of dust aerosols from extinction, backscattering and depolarization lidar measurements using various particle scattering models

paper_id: semanticscholar:4da7612bdd6f94e88cd0dced93dbf12e730994b0
tier: T2
source_used: pdf_paper_url_pymupdf
warning: none

## Intro

Due to its annual emission and residence time, mineral dust
dominates global aerosol by mass and impacts the Earth sys-
tem in various aspects and scales (Kok et al., 2017). It di-
rectly modulates the Earth radiation budget by scattering and
absorbing atmospheric radiation (Miller and Tegen, 1998)
and in an indirect way by taking part in cloud formation
(Ansmann et al., 2019; Bangert et al., 2012; DeMott et al.,
2003; Rosenfeld et al., 2001; Seifert et al., 2010). Addition-
ally, it contributes to ecosystem dynamics and biogeochem-
istry during cycling processes (Miller et al., 2004; Yu et al.,
2015). Moreover, the occurrence of intense dust outbreaks
reduces visibility, posing potential hazards for transporta-
tion and outdoor activities. Long-term exposure to dense dust
aerosols harms human health, causing respiratory issues and
Published by Copernicus Publications on behalf of the European Geosciences Union.

6788
Y. Chang et al.: Retrieval of microphysical properties of dust aerosols from lidar measurements
cardiovascular diseases (Giannadaki et al., 2014). Therefore,
it is crucial to monitor and retrieve the distribution and prop-
erties of dust aerosols so as to enhance our understanding
of their role in the Earth system and their impact on human
society.
The light detection and ranging (lidar) is a unique tech-
nique for obtaining vertically resolved information on dust
aerosols. Optical properties measured by state-of-the-art li-
dars, such as lidar ratio (LR), particle linear depolarization
ratio (PLDR), and ﬂuorescence, have been used to iden-
tify and distinguish dust aerosols from others (Burton et al.,
2012; Nicolae et al., 2018; Veselovskii et al., 2022). Never-
theless, quantitative retrievals of microphysical properties of
dust aerosols, such as the volume size distribution (VSD) and
complex refractive index (CRI) from lidar measurements, re-
main challenging and limited. This is partly due to the short-
age of applicable particle scattering models that precisely
describe the backscattering properties of large non-spherical
particles. It has been revealed by a number of investigators
that the Lorenz–Mie theory for spherical particles is unable
to reproduce the laboratory-measured ﬂat phase function of
dust particles for sideward and quasi-backward directions
(Nakajima et al., 1989; Volten et al., 2001). The spheroidal

## Method

spheroids and calculates the single-scattering properties with
a combination of advanced numeric methods (Dubovik et
al., 2006), might also encounter difﬁculties in simulating
backscattering due to limited computational accuracy unable
to consider the impact of complex morphology of highly ir-
regular particles, although it performs well on simulating for-
ward and side scattering (Huang et al., 2023; Saito and Yang,
2023).
To date, only a limited number of studies have been con-
ducted to retrieve dust aerosols from lidar measurements.
The initial work by Veselovskii et al. (2010) combined
the spheroidal model with regularization inversion of 3β
(backscattering coefﬁcients at 355, 532, and 1064 nm) +2α
(extinction coefﬁcients at 355 and 532 nm) measurements.
The authors also examined the impact of other factors on re-
trievals, such as the spectral dependence of the CRI and the
inclusion of depolarization at 355 nm in the inversion dataset.
Müller et al. (2013) utilized both the spherical and spheroidal
models to invert measurements acquired during the Saharan
Mineral Dust Experiment (SAMUM) campaign and subse-
quently compared the results with Aerosol Robotic Network
AERONET retrievals and in situ measurements. Tesche et
al. (2019) conducted case studies to investigate the effect
of employing different combinations of depolarization mea-
surements as input for the inversion of lidar optical data into
dust aerosol microphysical properties. These studies high-
light the signiﬁcance of considering the non-sphericity of
dust particles and the potential of acquiring height-resolved
dust microphysical properties with lidar. However, there re-
mains a lack of comprehensive simulation studies to better
understand the limitations of different scattering models for
lidar–aerosol retrieval, as well as the extent of improvement
when incorporating depolarization data. The following issues
are currently in need of further investigation:
1. Considering that the limited sensitivity of (3β + 2α)
measurements to the size distribution of large parti-
cles has been acknowledged in spherical aerosol re-
trieval (Chang et al., 2022), is this still the case for non-
spherical dust retrieval? Can it be ameliorated by incor-
porating depolarization measurements?
2. If there are other non-spherical models applicable apart
from the spheroidal model, how does one evaluate their
performances in terms of the capability of reproducing
real lidar measurements and the accuracy and stability
of the retrieval process?
3. How do different particle scattering models and combi-
nations of input measurements inﬂuence the retrievals,
and consequently what do the differences in the re-
trievals imply to the estimation of dust radiative effects?
Recently, a new particle scattering model, known as the
irregular–hexahedral (IH) model, aiming to mimic light scat-
tering of large irregular-shaped particles such as mineral dust
and volcanic ash has been proposed and developed (Saito et
al., 2021; Saito and Yang, 2021). Compared to the spheroidal
model, the IH model utilizes more realistic shapes to rep-
resent dust morphology and exploits advanced computa-
tional methods to improve the accuracy towards 180° scat-
tering direction by, for example, accounting for the coher-
ent backscattering enhancement effect (CBE; Borovoi et al.,
2013). However, in spite of continuous callings for imple-
menting the IH model in more lidar applications (Castellanos
et al., 2024; Haarig et al., 2022; Saito et al., 2021), there is a
lack of research that applies the IH model to lidar data inver-
sion and compares the IH model with other applicable scat-
tering models (such as the spherical and spheroidal models)
in order to better understand its strengths and limitations in
terms of lidar–aerosol retrieval.
To address these issues, we conducted comprehensive sim-
ulations and real case studies using the Basic Algorithm for
Retrieval of Aerosol with Lidar (BOREAL) algorithm, which
allows an investigation of different particle scattering mod-
els by using them to simulate aerosol optical properties (for-
ward calculation) and retrieve aerosol microphysical proper-
ties (inverse process) (Chang et al., 2022). Speciﬁcally, we
assess the spherical, spheroidal, and IH models, and partic-
ularly we focus on the performances of the latter two non-
spherical models with regards to the capability of reproduc-
ing real lidar measurements as well as the retrieval accuracy
different measurement combinations are inverted. Section 2
provides a brief overview of the BOREAL algorithm, the
used scattering models, and the lidar system and a summary
of dust properties reported in previous literature. Section 3
presents comparisons of optical properties simulated with
Atmos. Chem. Phys., 25, 6787–6821, 2025
https://doi.org/10.5194/acp-25-6787-2025

Y. Chang et al.: Retrieval of microphysical properties of dust aerosols from lidar measurements
6789
the scattering models. Sections 4 and 5 showcase retrievals
derived by inversion of synthetic optical data and real mea-
surements, respectively. Discussions are presented in Sect. 6,
followed by conclusions in Sect. 7.
2
Methodology
2.1
BOREAL algorithm
Considering an ensemble of poly-dispersed, randomly orien-
tated aerosol particles of which each single particle follows
the independent scattering process (Mishchenko et al., 2002),
the extinction coefﬁcient (α) and the ij entry of the phase
matrix (Pij) can be respectively expressed as
α (λ,m) =
rmax
Z
rmin
kα (λ,m,r) dV (r)
dr
dr,
(1)
Pij (λ,m,2) =
1
σsca (λ,m)
rmax
Z
rmin
kij (λ,2,m,r) dV (r)
dr
dr, (2)
where
dV (r)
dr
signiﬁes the VSD of the particle ensemble;
kα (λ,m,r) and kij (λ,2,m,r) are the kernels correspond-
ing to the extinction and phase matrix elements, respectively,
which are functions of the wavelength (λ), the CRI consist-
ing of the real part (mR) and the imaginary part (mI) and the
particle radius (r). In addition, kij is also a function of the
scattering angle (2). The σsca is the scattering coefﬁcient de-
rived in a similar way to α.
From Eqs. (1)–(2), the backscattering coefﬁcient (β),
which describes the scattering intensity in the backward di-
rection, and the particle linear depolarization ratio (PLDR;
δ), which describes the ratio of the perpendicular-to-parallel
polarization components of the backscattered light, are given
by
β (λ,m) = σsca (λ,m)P11 (λ,m,π)
4π
,
(3)
δ (λ,m) = P11 (λ,m,π) −P22 (λ,m,π)
P11 (λ,m,π) + P22 (λ,m,π),
(4)
respectively. It is well-demonstrated that P11 ≥P22 and
the equality hold for spherical particles (Mishchenko et
al., 2002). Therefore, the PLDR is an indicator of particle
sphericity, with δ = 0 for spheres and 0 < δ < 1 for non-
spherical particles that are beyond the Rayleigh scattering
regime.
The total volume concentration (Vt), effective radius (reff),
and single scattering albedo (SSA; ϖ) are deﬁned as
Vt =
rmax
Z
rmin
dV (r)
dr
dr,
(5)
reff =
R rmax
rmin
dV (r)
dr dr
R rmax
rmin
1
r
dV (r)
dr dr
,
(6)
ϖ = σsca (λ,m)
α (λ,m) .
(7)
Together with VSD and CRI, they characterize the micro-
physical state of an aerosol particle ensemble and are referred
to as the state parameters. Note that another deﬁnition of reff
for non-spherical particles is (Foot, 1988)
reff = 3
R ∞
0 v (r) dN(r)
dr dr
4
R ∞
0 a (r) dN(r)
dr dr
,
(8)
where v and a are the volume and average projected area of a
single particle. Saito and Yang (2022) pointed out that these
two deﬁnitions are identical for spherical particles, while a
bias of ∼10 %–20 % between Eqs. (6) and (8) will arise
for non-spherical particles depending on the extent of non-
sphericity if the volume-equivalent radius (i.e. the radius of
the sphere with the same volume of the represented non-
spherical particle) is taken as the size descriptor. Through-
out this study, we adopt the Eq. (6) to calculate reff, con-
sistent with all the studies that are selected for comparisons
(Sects. 2.2.1, 6.3).
To effectively retrieve aerosol state parameters from li-
dar measurements, the BOREAL algorithm was developed.
Here we recap on its inversion principle and retrieval pro-
cess, while more detailed description can be found in Chang
et al. (2022). The inversion is achieved by making maximum
likelihood estimation (MLE) of the state parameters, which
can be converted to a non-linear optimization procedure.
Compared to other retrieval methods based on constrained
linear inversion (e.g. Müller et al., 1999, 2019; Veselovskii
et al., 2002, 2010), this strategy allows one to conveniently
account for a priori constraints and simultaneously consider
the uncertainties in measurements and in a priori constraints.
Furthermore, VSD and CRI are retrieved simultaneously,
which greatly simpliﬁes the determination of solution space
and thus improves retrieval efﬁciency. The relationship be-
tween the generalized measurement vector (y) and the state
vector (x) that is composed of VSD representation and CRI
can be expressed as
yi = f i (x) + εi,
(9)
where i from 1 to 3 denotes lidar measurements (i = 1),
virtual measurements for the smoothing constraint on VSD
(i = 2), and virtual measurements for the a priori constraint
on CRI. Each measurement vector is the sum of the mea-
surement error (εi) and the theoretical truth that is calculated
from the state vector using the forward model (f i). The for-
ward model mapping the state vector to optical properties
(i.e. f 1) is based on the particle scattering theory and is re-
ferred to as the particle scattering model. The MLE results in
the minimization of the following objective function:
φ (x) =
3
X
i=1

yi −f i (x)
T C−1
i

yi −f i (x)

,
(10)
https://doi.org/10.5194/acp-25-6787-2025
Atmos. Chem. Phys., 25, 6787–6821, 2025

6790
Y. Chang et al.: Retrieval of microphysical properties of dust aerosols from lidar measurements
where Ci is the measurement covariance matrix correspond-
ing to yi.
For the sake of clarity and completeness, we brieﬂy in-
troduce the retrieval process. The state vector has a size of
10, composed of the weights of 8 log-equidistance size bins
representing the VSD, one for mR and one for mI. The re-
trieval is performed for a set of predeﬁned inversion win-
dows, [rmin,rmax]. Each inversion window does not neces-
sarily have overlapped regions with others, and the union of
all inversion windows covers a range of 0.05–15 µm where
the measurements are considered to be sensitive to the state
vector. For each inversion window, an individual solution to
Eq. (10) is derived, and the corresponding Vt, reff, and SSA
are successively calculated from Eqs. (5)–(7). After all the in-
dividual solutions are found, the qualiﬁed ones are selected
by considering the ﬁtting error and the shape of the VSD. The
statistical quantities (mean and standard deviation) of the se-
lected individual solutions are output as the ﬁnal retrieved
state parameters.
In this study, apart from the spherical model used in the
preliminary version (Chang et al., 2022), two non-spherical
models were integrated into BOREAL (Sect. 2.3). Further-
more, BOREAL is modiﬁed to be able to take into account
the spectral variability of dust mI (Sect. 2.2.2).
2.2
A priori information on dust microphysical properties
This section reviews previous studies on dust microphysical
properties including size, morphology, and mineralogy. It ra-
tionalizes the modiﬁcation of BOREAL aiming at dust re-
trieval and provides bases for the choice of scattering models
and the setup of sensitivity study.
2.2.1
Size and morphology
Dust aerosols are mostly generated by wind erosion from arid
and semi-arid regions (Schuttleﬁeld et al., 2007). Particles
of around 100 µm in diameter directly lifted by wind (salta-
tion) move in ballistic trajectories. When striking the soil
bed, their impacts eject dust particles (∼0.1–50 µm) from
loose soil aggregates; some saltating particles also fragment
themselves into dust aerosols (Shao, 2008). Based on results
of wind tunnel experiments, Alfaro and Gomes (2001) de-
scribed dust size distribution at emission with three lognor-
mal modes (geometric median diameters of 1.5 (ﬁne mode),
6.7 (coarse mode), and 14.2 (giant mode) µm, respectively)
of which the fractions depend on wind friction velocity. The
higher the wind speed, the larger amount of emission of
smaller dust particles due to the increasing kinetic energy
of the saltating particles. Several studies have indicated the
presence of ﬁne-mode dust by in situ measurements (Gomes
et al., 1990; Kaaden et al., 2009; Kandler et al., 2009) or
remote sensing retrievals (Eck et al., 2008). On the other
hand, a study on the dynamic of dust size over southwest-
ern Asia by Reid et al. (2008) conversely showed no trace
of the ﬁne mode. Moreover, they concluded that the coarse
mode is not inﬂuenced by production wind speed but rather
soil properties such as geomorphology or roughness length,
which was further supported by an emission size model in-
spired by the mechanism of fragmentation of brittle mate-
rials (Kok, 2011a, b). After emission, giant-mode particles
are preferentially removed by gravitational settling, while the
coarse-mode particles can steadily remain airborne and travel
long distances (Tegen and Lacis, 1996). For example, parti-
cles with size 1 and 10 µm in diameter will have theoretical
deposition velocities of ∼3 × 10−5 and ∼3 × 10−3 m s−1,
respectively (Wallace and Hobbs, 2006). However, analysis
of data from in situ measurements (Maring et al., 2003; Reid
et al., 2008) as well as large-scale closure experiments like
the Saharan Aerosol Long-Range Transport and Aerosol-
Cloud-Interaction Experiment (SALTRACE; Weinzierl et al.,
2017) and the Chemistry-Aerosol Mediterranean Experimen-
t/Aerosol Direct Radiative Impact on the regional climate in
the Mediterranean region (ChArMEx/ADRIMED; Denjean
et al., 2016) showed the settling rate of large dust particles
is slower than that predicted by gravitational settling. The
underlying reasons impacting the transport capability can be
the presence of strong horizontal winds (van der Does et
al., 2018), turbulence (Denjean et al., 2016; Garcia-Carreras
et al., 2015), particle non-sphericity (Huang et al., 2020;
Mallios et al., 2020), and electrostatic forces between the
charged dust particles (Toth III et al., 2020). Furthermore,
dust size distribution could be reshaped by coating through
cloud processing (Wurzler et al., 2000), chemical reactions
with trace gases and pollutants (Matsuki et al., 2005), and in-
cloud or below-cloud scavenging (Mahowald et al., 2014).
Thus, there is wide tempo-spatial variability of the dust size
spectrum.
Since ﬁne-mode dust is less ubiquitous and easy to mix
with anthropogenic ﬁne-mode aerosols (e.g. Denjean et al.,
2016; Kandler et al., 2009; Weinzierl et al., 2009), and li-
dar measurements are not sensitive to giant-mode dust due
to the maximum wavelength of 1064 nm (Müller and Quen-
zel, 1985; Veselovskii et al., 2004), we summarized previous
in situ measurements of coarse-mode dust in Table 1, where
the volume median radius (rV), geometric standard devia-
tion (Sg), and reff of the lognormal ﬁt are presented. The rV,
Sg, and reff in these studies show ranges of 0.78–9.97, 1.46–
2.4, and 0.64–6.79 µm, respectively. The wide variations of
the dust size from study to study are not only related to the
differences in dust sources, transport, and ageing processes,
but also attributed to the different nature of the measurement
from each instrument. A further discussion of these measure-
ments is presented in Sect. 6.2.
Scanning electron microscopic images show that shapes
of individual dust particles can be platelets, irregular poly-
hedrons, or the form of aggregates. One of the major mor-
phological parameters characterizing dust non-sphericity is
the aspect ratio (AR). There are different deﬁnitions of AR
adopted in dust modelling and shape measurements (e.g. Bi
Atmos. Chem. Phys., 25, 6787–6821, 2025
https://doi.org/10.5194/acp-25-6787-2025

Y. Chang et al.: Retrieval of microphysical properties of dust aerosols from lidar measurements
6791
Table 1. Compilation of mineral dust coarse-mode volume median radius (rV), geometric standard deviation (Sg), and effective radius (reff)
reported in previous studies. The marker “NA” means “not available”.
Method
Dust source
Region
rV (µm)
Sg
reff (µm)
Study
Near the source
Aerodynamic method
Sahara
Algeria
1.25–1.75a
1.8
1.05–1.47
Gomes et al. (1990)
Canary Islands
1.9–2.2
NA
NA
Maring et al. (2003)
1.5
NA
NA
Rodríguez et al. (2011)
Arabian Gulf
UAE
1.5–2.5a
1.7–2.2
1.10–2.17
Reid et al. (2008) –
UAE2
Optical particle counter
(OPC)
Sahara
Niger
2.25
1.73
1.94
Osborne et al. (2008) –
DABEX
Southern
Morocco
0.78–2.41
1.85–1.9
0.64–1.96
Weinzierl et al. (2009)
– SAMUM-1
Algeria, Mali
1.20–1.64b
1.46–1.72
1.05–1.43
Ryder et al. (2013) –
Fennec
Eastern Asia
Northern China
2–2.5
NA
NA
Tian et al. (2020)
During the transport
Aerodynamic method
Sahara
Puerto Rico
1.65–1.95
NA
NA
Maring et al. (2003)
1.7–1.8
2–2.2
1.25–1.42
Reid et al. (2003b) –
PRIDE
OPC
Sahara
Puerto Rico
4–5
1.5
3.68–4.61
Reid et al. (2003b) –
PRIDE
Western
Mediterranean
3.52–9.97
1.8–2.4
2.82–6.79
Denjean et al. (2016) –
ChArMEx/ADRIMED
Cabo Verde
0.91–1.60
1.64–1.82
0.76–1.42
Weinzierl et al. (2011)
– SAMUM-2
Eastern
Atlantic
1.82–2.66b
1.72–2.23
1.57–2.08
Ryder et al. (2018) –
ARE-D
Eastern Asia
Southern Japan
2.6–3.4
NA
NA
Pan et al. (2015)
a Aerodynamic radius. b The values presented here represent the “equivalent” mode that have the same reff and effective variance with the “Mode 2 + Mode 3” in their studies.
The deﬁnition of the effective variance can be found in Saito and Yang (2022).
et al., 2010; Kandler et al., 2011; Reid et al., 2003a). Huang
et al. (2020) compared dozens of measurements of AR dis-
tributions after converting them to the same AR descriptor
and found that the dependence of dust shape on particle size
and source region is not statistically signiﬁcant, while during
transport, the overall non-sphericity could either increase be-
cause of the relatively higher gravitational settling of more
spherical particles or decrease due to potential coating pro-
cesses.
2.2.2
Complex refractive index
The complex refractive index (CRI) of mineral dust mainly
depends on its chemical composition and therefore is re-
lated to the mineralogy of the source soil. The hematite and
goethite, which are two main mineral compositions of dust
particles, are light-absorbing at ultraviolet (UV) and visi-
ble (VIS) wavelengths (Sokolik and Toon, 1999). The dust
CRI is also partly inﬂuenced by the mixing states with other
aerosol species such as sulfate and sea salt (Kandler et al.,
2009, 2011). Here we review two representative studies of
Kandler et al. (2011) and Di Biagio et al. (2019), where spec-
tral CRIs of dust samples from various sources were pro-
vided. Kandler et al. (2011) sampled Saharan dust aerosols
at a ground station (4 m above the ground) in Praia, Cabo
Verde, and calculated the spectral CRI based on the mea-
sured volume fractions of the chemical components using
a homogeneous internal mixing rule (Ouimette and Flagan,
1982). In a wavelength range of 355–2000 nm, the results
(denoted K11 and summarized in Table 4 of that paper)
https://doi.org/10.5194/acp-25-6787-2025
Atmos. Chem. Phys., 25, 6787–6821, 2025

6792
Y. Chang et al.: Retrieval of microphysical properties of dust aerosols from lidar measurements
show spectrally independent real parts (mR) varying 1.56–
1.58 and spectrally dependent imaginary parts (mI) varying
0.34 × 10−3–1.4 × 10−2. Di Biagio et al. (2019) retrieved
spectral CRIs for samples from global dust sources by ﬁt-
ting laboratory nephelometer (for scattering coefﬁcients) and
aethalometer (for absorption coefﬁcients) measurements be-
tween 370 and 950 nm. Similarly, the results (denoted D19
and summarized in Table 4 of that paper) show spectrally
independent mR varying 1.48–1.55 among different sources
and spectrally
