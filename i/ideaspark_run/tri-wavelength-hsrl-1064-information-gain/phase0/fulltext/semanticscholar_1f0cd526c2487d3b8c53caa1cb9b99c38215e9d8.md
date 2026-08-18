# Retrieving UV–Vis spectral single-scattering albedo of absorbing aerosols above clouds from synergy of ORACLES airborne and A-train sensors

paper_id: semanticscholar:1f0cd526c2487d3b8c53caa1cb9b99c38215e9d8
tier: T2
source_used: pdf_paper_url_pymupdf
warning: none

## Intro

Aerosol–cloud interactions continue to be the largest source
of uncertainty in predicting the role of aerosols in climate
(IPCC, 2021). One of the main hurdles is the lack of com-
prehensive knowledge about the complex microphysical and
optical processes of the aerosol–cloud system that govern
the resultant impact on the regional and global climate sys-
tems. The transoceanic transport of ﬁne-mode aerosol from
biomass burning and coarse-mode mineral aerosols from
dust storms has been well documented using ground and re-
mote sensing observations (Prospero et al., 2002; Kaufman
et al., 2005; Chand et al., 2008; Torres et al., 2012). The
long-range transport of aerosols often takes place above low-
level clouds. Lofted layers of aerosols above the boundary
layer and over the clouds have a longer lifetime in prevail-
ing wind conditions across the oceans and, therefore, have
a higher chance of long-range transport at intercontinental
scales. Elevated aerosol layers over clouds are commonly
observed during ﬁeld campaigns (Zuidema et al., 2016; Re-
demann et al., 2021) as well as from satellites (Chand et
al., 2008; Wilcox et al., 2009; Torres et al., 2012; Jethva
et al., 2018) over several regions of the world. Unlike the
cloud-free conditions in which aerosols generally produce
a cooling effect on climate, the presence of elevated lay-
ers of absorbing aerosols over clouds can potentially exert
a large positive forcing through enhanced atmospheric heat-
ing resulting from aerosol–cloud radiative interactions (Hsu
et al., 2003; Keil and Haywood, 2003; Chand et al., 2009;
de Graaf et al., 2012; Zhang et al., 2016; Kacenelenbogen
et al., 2019). Thus, if not considered in the global estimates,
aerosols lofted over the cloud can introduce signiﬁcant un-
certainty in the net aerosol forcing estimates. Even the sign
of aerosol forcing will remain unknown until we can produce
global, reliable, quantitative observations of aerosol loading
above clouds.
Eswaran et al. (2015), using Cloud–Aerosol Lidar with
Orthogonal Polarization (CALIOP), Moderate Resolution
Imaging Spectroradiometer (MODIS), and Ozone Monitor-
ing Instrument (OMI) data for the Bay of Bengal region,
showed that the critical cloud fraction (CCF) – the cloud frac-
tion at which the sign of aerosol radiative forcing switches
from negative (cooling) to positive (warming) – is strongly
dependent on the single-scattering albedo (SSA) of aerosols
above the cloud. A seasonal shift in SSA from about 0.97
to 0.9 reduced the CCF from 0.28 to 0.13. Along the same
line, Chand et al. (2009) estimated the critical cloud frac-
tion to be 0.4 for the southeastern Atlantic Ocean and further
stated that it is strongly sensitive to the amount of solar ra-
diation absorbed by aerosols, which in turn depends on the
columnar aerosol loading and absorption capacity (SSA) of
aerosols as well as the albedo of the underlying clouds. In
addition to their direct effects, absorbing aerosols above the
clouds can produce a semi-direct effect on the cloud proper-
ties underlying the absorbing aerosol layer (Wilcox, 2012).
On the aerosol modeling aspect, different climate models
treat aerosol–cloud interaction processes differently, which
results in the largest inter-model discrepancies in aerosol
forcing assessments, particularly over the absorbing aerosol–
cloud overlap regions, i.e., the southeastern Atlantic Ocean
and Southeast Asia (Schulz et al., 2006).
The magnitude and spatiotemporal extent of these effects
are driven by several factors, including the magnitudes of
the above-cloud aerosol optical depth (ACAOD), the absorp-
tion capacity of aerosols (SSA), and properties of underly-
ing clouds (e.g., cloud optical depth), cloud fraction, and
spatiotemporal frequency of absorbing aerosols above the
cloud. Satellite observations have unambiguously shown the
presence of absorbing aerosols above clouds over several
regions of the world on a monthly to seasonal scale (De-
vasthale and Thomas, 2011; Jethva et al., 2018). These re-
gions include the southeastern Atlantic Ocean and Southeast
Asia, where massive quantities of biomass burning aerosols
are often found to overlie a low-level stratocumulus cloud
deck from June through September and in March and April,
respectively; the tropical Atlantic Ocean, where large-scale
dust plumes resulting from outbreaks over the Saharan desert
overlie oceanic clouds; and northeastern Asia, where dust
transported from the Taklimakan and Gobi deserts possibly
mixed with the regional pollution overlays clouds along the
eastward transport pathways.
In the past decade, the development of several independent

## Method

satellite-based active and passive sensors has been a break-
through. These techniques have shown the potential to re-
trieve ACAOD using measurements from different A-train
sensors, including CALIOP and CALIPSO (Hu et al., 2007;
Atmos. Meas. Tech., 17, 2335–2366, 2024
https://doi.org/10.5194/amt-17-2335-2024

H. T. Jethva et al.: Above-cloud aerosol absorption from satellite–airborne synergy
2337
Chand et al., 2008), Aura and OMI (Torres et al., 2012),
Aqua and MODIS (Jethva et al., 2013; Meyer et al., 2015),
and Parasol and POLDER (Waquet et al., 2009). It is im-
perative for the algorithms designed for the passive sensors
to assume the microphysical and optical properties of both
aerosols and clouds. The theoretical sensitivity analysis doc-
umented in these papers shows that the uncertainty in retriev-
ing ACAOD is primarily governed by the optical properties
of aerosols assumed in the inversion. In particular, the as-
sumption of aerosol SSA is known to be the largest source
of uncertainty in the inversion. For instance, an uncertain
value of aerosol SSA by ± 0.03 can result in an error in the
range of +50 % to −10 % in ACAOD at COD of 10 (Torres
et al., 2012; Jethva et al., 2013). The errors in the retrieved
ACAOD can be even greater, given the larger perturbation
in SSA, especially at higher ACAODs coupled with lower
CODs. Peers et al. (2015) demonstrated a method based on
the polarized and total radiance measurements of POLDER
to show that the radiances at 490 and 865 nm can be inter-
preted as a coupled total and absorption ACAOD given that
the scattering optical depths of aerosols and their size distri-
bution are known.
In this paper, we introduce a novel algorithm that com-
bines airborne measurements of the above-cloud AOD and
satellite measurements of radiances in the near-UV and
visible-near-IR regions of the spectrum to retrieve the SSA
and aerosol-corrected COD simultaneously for scenes iden-
tiﬁed with absorbing aerosols overlaying low-level water
clouds. This work builds upon the “color ratio” (CR) tech-
nique previously applied to OMI (Torres et al., 2012; Jethva
et al., 2018) and MODIS (Jethva et al., 2013, 2016) sensors.
Radiative transfer simulations show that a priori informa-
tion on the ACAOD enables the CR algorithm to retrieve the
above-cloud SSA, which otherwise is assumed in the original
method.
Section 2 describes the physical basis of the proposed syn-
ergy algorithm. The airborne and satellite datasets and their
collocation approach are presented in Sect. 3. The optical–
microphysical models of aerosols and clouds employed in
the algorithm are discussed in Sect. 4. The retrieved spec-
tral single-scattering albedo above clouds and its comparison
with equivalent airborne and ground-based measurements
and inversions are presented in Sect. 5. The impact of aerosol
absorption on cloud optical depth retrievals is examined in
Sect. 6. Expected uncertainties in the retrieved SSA to the
input ACAOD and different assumptions made in the algo-
rithm are quantiﬁed and discussed in Sect. 7. The concluding
remarks, a potential application of the proposed algorithm to
the CALIOP–OMI–MODIS synergy, and its implications for
future satellite missions are presented in Sect. 8.
2
Physical basis
Light-absorbing carbonaceous particles generated from
biomass burning activities and windblown mineral dust
aerosols exhibit a strong wavelength dependence in the UV
to visible (Vis) to shortwave-infrared region (SWIR) (Kirch-
stetter et al., 2004; Russell et al., 2010). On the other hand,
water clouds exhibit near-neutral wavelength dependence of
extinction in this part of the spectrum. Therefore, when ab-
sorbing media with strong wavelength-dependent absorption
characteristics lie above the clouds, the net effect observed
from space will likely show a stronger spectral signature than
what would be expected from just the clouds alone. In other
words, this kind of situation produces a strong color ratio ef-
fect, which can be seen in the TOA measurements made by
satellite sensors such as OMI (Torres et al., 2012), MODIS
(Jethva et al., 2013), and OMI and MODIS combined (De
Graaf, et al., 2019).
The CR method initially developed and applied to the
OMI’s near-UV observations retrieves ACAOD and COD
simultaneously under an assumed state of the atmosphere.
The inversion method physically relies on an unambigu-
ous color ratio effect, where the TOA reﬂectance at shorter
wavelengths is lower than that at longer wavelengths, caused
by absorbing aerosols having strong wavelength-dependent
absorption characteristics when overlaying low-level water
clouds. The assumptions involved in the retrieval process in-
clude aerosol size distribution, aerosol real and imaginary
parts of the refractive index, aerosol vertical proﬁle, and
optical–microphysical properties of underlying water clouds.
We invoked the radiative transfer (RT) calculations to simu-
late this effect using a vector discrete ordinate RT model,
VLIDORT (Spurr, 2006).
Figure 1 shows the simulated reﬂectance ratio vs. single-
channel reﬂectance for the near-UV (354 and 388 nm) and
visible wavelength (470 and 860 nm) domains for an at-
mosphere in which carbonaceous aerosols are assumed to
overlay a low-level cloud deck. The particle size distribu-
tion (PSD) and spectral properties of aerosols are taken from
long-term direct and almucantar measurements (Version 3,
Level 2) made by the Aerosol Robotic Network (AERONET)
sun photometer at Mongu (15.25° S, 23.15° E), Zambia, in
central–southern Africa. The vertical proﬁle of aerosols was
assumed to follow a quasi-Gaussian distribution with maxi-
mum concentration at 3.0 km with an underlying cloud deck
of 500 m depth placed between 1.0 and 1.5 km; both are gen-
erally consistent with the vertical feature mask produced by
CALIOP over the southeastern Atlantic Ocean. Each dot in
Fig. 1 represents RT simulation for a speciﬁc pair of the
imaginary part of the refractive index and COD correspond-
ing to a single pair reﬂectance and color ratio between shorter
and longer wavelengths. The presence of absorbing aerosols
above the cloud produces a signiﬁcant reduction in the re-
ﬂectance and color ratio. For a given AOD, the slope of the
solid line depends on both the imaginary index of the lofted
https://doi.org/10.5194/amt-17-2335-2024
Atmos. Meas. Tech., 17, 2335–2366, 2024

2338
H. T. Jethva et al.: Above-cloud aerosol absorption from satellite–airborne synergy
aerosol layer above the cloud and the COD of the cloud layer
underneath the aerosol layer. Thus, for a given value of AOD,
TOA measurements from OMI and MODIS at the respective
wavelength pairs can be directly associated with a pair of
the imaginary part of the refractive index, which can also be
expressed as SSA, and COD. This forms the basis of the pro-
posed above-cloud aerosol retrieval.
3
Datasets
3.1
Airborne measurements
ORACLES (ObseRvations of Aerosols above CLouds and
their intEractionS) was a 5-year NASA EVS-2 (Earth Ven-
ture Suborbital-2) airborne campaign conducted over the
southeastern Atlantic Ocean and off the western coast of
central and southern Africa with three intensive observation
periods during the biomass burning seasons of 2016, 2017,
and 2018. The investigation was designed to acquire high-
quality, in situ, and remote sensing measurements of aerosols
and clouds for studying key atmospheric processes that de-
termine the climate impacts of the aerosol–cloud system. A
detailed overview of the ORACLES campaign, scientiﬁc ob-
jectives, and instrumentation is presented in Redemann et
al. (2021). Of the various aerosol–cloud measurements ac-
quired during ORACLES, the datasets directly relevant and
used in the present work are the direct measurements of
spectral aerosol optical depth over clouds from the airborne
High Spectral Resolution Lidar-2 (HSRL-2) and Spectrom-
eter for Sky-Scanning, Sun-Tracking Atmospheric Research
(4STAR) sun photometer. Additionally, we also use the in
situ inlet-based measurements of spectral SSA acquired from
the Hawaii Group for Environmental Research (HiGEAR)
sensors for relative comparison against the satellite-based
SSA retrievals from OMI and MODIS. In the following sub-
sections, we provide a brief description of both datasets.
3.1.1
High Spectral Resolution Lidar-2 (HSRL-2)
The HSRL-2 developed at NASA Langley makes detailed
vertical measurements of aerosol backscatter and depolariza-
tion (355, 532, 1064 nm) and extinction at 355 and 532 nm
wavelengths via the HSRL technique to characterize aerosols
and clouds. The HSRL technique takes advantage of the
spectral distribution of the lidar return signal to distinguish
aerosol and molecular signals and thereby measure aerosol
extinction and backscatter independently, without a priori as-
sumptions on the aerosol type and/or aerosol extinction to
backscatter ratio. HSRL2 ﬂew on board NASA’s ER-2 air-
craft during ORACLES-1 and the P3-Orion aircraft during
ORACLES-2 and ORACLES-3 deployments, making a to-
tal of 7, 15, and 15 ﬂights, respectively, providing direct
measurements of the above-cloud column AOD over the
southeastern Atlantic Ocean. Additional details describing
the HSRL-2 aerosol measurements are given by Burton et
al. (2018), and those acquired during the ORACLES mission
are provided by Harshvardhan et al. (2022).
3.1.2
Spectrometer for Sky-Scanning, Sun-Tracking
Atmospheric Research (4STAR)
The 4STAR is an advanced, next-generation spectrometer
developed at the NASA Ames Research Center by the sun
photometer and satellite team (Dunagan et al., 2013; Shi-
nozuka et al., 2013; Segal-Rosenheimer et al., 2014; Pistone
et al., 2019; LeBlanc et al., 2020), in collaboration with Bat-
telle, Paciﬁc Northwest Division. The 4STAR sensor, in addi-
tion to measuring spectral measurements of AOD above the
platform in the range 350 to 1700 nm, extends the capabil-
ities of the previously developed AATS sensor by adding a
sky-scanning mechanism that enables the retrieval of com-
plex refractive index, shape, and aerosol size distribution.
4STAR can also make measurements of column trace gases
(e.g., NO2) to enhance the accuracy of aerosol measurements
via improved aerosol–gas separation. The 4STAR instrument
has been integrated on board multiple airborne research ves-
sels during different ﬁeld campaigns, including TCAP during
2012 and 2013, the SEAC4RS ﬁeld experiment (based out of
Houston, Texas) in 2013, the Arctic ﬁeld campaign ARISE
(based out of Fairbanks, Alaska) in 2014, the NAAMES ﬁeld
mission (based out of St. John’s, Newfoundland, Canada) in
2015, and KORUS-AQ based in South Korea in 2016.
4STAR on board NASA’s P3-Orion aircraft ﬂew over
the southeastern Atlantic Ocean during all three ORACLES
deployments (September 2016, August 2017, and October
2018) and acquired accurate measurements of spectral AODs
of biomass burning aerosols in the region in both cloud-free
and above-cloud aerosol areas. The spectral AODs measured
from the direct sun measurements above the clouds, owing to
their higher accuracy, constitute a valuable dataset not only
for validating the satellite retrievals of ACAOD but also for
retrieving SSA when combined with satellite radiance mea-
surements, as demonstrated in the present work.
In addition to making direct measurements of spectral
AODs from UV to near-infrared wavelengths, 4STAR also
performed sky scans under favorable ﬂying conditions in ei-
ther the principal plane or almucantar. The acquired spec-
tral diffuse radiance measurements were processed using a
modiﬁed version 2 AERONET retrieval algorithm described
in Dubovik and King (2000). The AERONET-like inversion
algorithm provided aerosol size distributions, refractive in-
dices, SSA, and AAOD, among other parameters. Out of a
total of 174 sky scans in ORACLES in 2016, 38 % (66) met
the quality control (QC) criteria adapted from the AERONET
QC available at https://aeronet.gsfc.nasa.gov/new_web/PDF/
AERONETcriteria_ﬁnal1.pdf (last access: 5 April 2024),
which are also listed in Pistone et al. (2019). Of particu-
lar interest to the present work, we used 4STAR sky-scan-
derived spectral SSAs at wavelengths 400, 500, and 660 nm
for comparison against satellite-derived above-cloud SSA
Atmos. Meas. Tech., 17, 2335–2366, 2024
https://doi.org/10.5194/amt-17-2335-2024

H. T. Jethva et al.: Above-cloud aerosol absorption from satellite–airborne synergy
2339
Figure 1. Radiative transfer simulations of TOA reﬂectance in the (a) near-UV (354–388 nm) and (b) visible-near-infrared (470–860 nm)
wavelength domains of an assumed atmosphere constituted by above-cloud carbonaceous aerosols with varying magnitudes of the imaginary
part of the refractive index and COD. The simulation is carried out for solar zenith, viewing zenith, and relative azimuth angles of 20, 30, and
120°, respectively, and assumed an aerosol layer with a quasi-Gaussian proﬁle with peak concentration at 4 km above sea level placed above
a 0.5 km thick cloud deck located between 850 and 900 hPa. Three scenarios of aerosol loading are presented, i.e., ACAOD of 0.25 (left),
0.5 (center), and 1.0 (right) at 500 nm; ACAODs at other wavelengths were adjusted following the assumed spectral dependence of aerosol
extinction. Solid (dotted) curves connecting simulations for the different values of the imaginary index (COD) represent sensitivity to aerosol
absorption (cloud brightness).
from OMI (388 nm) and MODIS (470 nm). The uncertain-
ties in the 4STAR-retrieved spectral SSAs are discussed
later in Sect. 5.5, in which the intercomparison of retrieved
SSA from the present work against those derived from other
ground and airborne sensors is presented.
3.1.3
HiGEAR PSAP and nephelometer in situ
observations of aerosol scattering and absorption
During the ORACLES ﬁeld campaign, aerosol absorption
and scattering properties were also measured in situ by PSAP
(470, 530, 660 nm) and the TSI three-wavelength neph-
elometer (450, 550, and 700 nm) of the Hawaii Group for
Environmental Research or HiGEAR, both on board P3 air-
craft. Additionally, two single-wavelength nephelometers (at
550 nm, Radiance Research) were also operated simultane-
ously to study the increase in light scattering as a function
of relative humidity (RH). The PSAP was not controlled in
terms of RH; however, its optical block was heated to ap-
proximately 50 °C in 2016 and 30 °C in 2017 to maintain RH
within the nephelometer lower than 40 %, thereby reducing
the artifacts due to changing RH. We adopted the following
steps, as suggested by the HiGEAR team, for selecting the
optimum values of in situ spectral SSA.
1. The PSAP absorption coefﬁcients were averaged using
measurements from the front and rear ends of the instru-
ment to increase the number of input data points.
2. Consider measurements when the carbon monoxide
(CO) measurements from COMA on board P3 and scat-
tering coefﬁcients from the TSI sensor are greater than
the respective median values obtained from all three
campaigns combined, i.e., CO of 142 ppbv and TSI scat-
tering coefﬁcients of 45, 36, and 27 mm−1 at 470, 530,
and 660 nm, respectively.
3. Calculate spectral SSA via TSI_Scat/(TSI_Scat +
PSAP_Abs) at 470, 530, and 660 nm.
Furthermore, we apply 100-point temporal averaging to
the high-frequency SSA measurements to reduce the noise
https://doi.org/10.5194/amt-17-2335-2024
Atmos. Meas. Tech., 17, 2335–2366, 2024

2340
H. T. Jethva et al.: Above-cloud aerosol absorption from satellite–airborne synergy
and variability associated with the measurements. The ﬁl-
tered, temporally averaged spectral SSA dataset from the
HiGEAR PSAP nephelometer is used in this study for the rel-
ative comparison against the satellite-based inversion of SSA
above the clouds. The aerosol datasets collected by HSRL-2,
4STAR, and HiGEAR teams for all 3 years of ORACLES
ﬁeld deployments were accessed from the NASA ESPO
archive web portal at https://espoarchive.nasa.gov/archive/
browse/oracles (last access: 5 April 2024).
3.2
Satellite observations
3.2.1
Ozone Monitoring Instrument (OMI)
OMI is a hyperspectral radiometer launched on NASA’s Aura
satellite in 2004, making measurements of reﬂected light
from the Earth in the spectral range of 270–500 nm to retrieve
information on trace gases and aerosols (Torres et al., 2007).
With a spectral resolution of 0.45–1.0 nm FWHM and instan-
taneous ﬁeld of view of 3 km binned to 13 × 24 km2 spatial
resolution at nadir, OMI observes the entire globe daily with
an orbital swath width of 2600 km at the ground (Levelt et
al., 2006). Post-2007, OMI observations have been affected
by a likely external obstruction that perturbs both the mea-
sured solar ﬂux and Earth radiance. This obstruction affect-
ing the quality of radiance at all wavelengths for a particular
viewing direction is referred to as the “row anomaly” (RA)
since the viewing geometry is associated with the row num-
bers on the charge-coupled device detectors. The RA issue
was detected for the ﬁrst time in mid-2007 with a couple of
rows, which, over the period of operation, expanded to other
rows in 2008 and later. At present, about half of the total
60 rows across the track are identiﬁed and ﬂagged as row-
anomaly-affected positions for which no physical retrievals
are performed. The details about this issue can be found
at https://ozoneaq.gsfc.nasa.gov/ (last access: 5 April 2024).
This has signiﬁcantly affected the sampling during post-2008
OMI measurements, where about half of the OMI swath is
blanketed by row anomaly ﬂags. As a result, the spatial cov-
erage is reduced to about half starting in 2009 compared to
earlier OMI measurements.
For the present work, the TOA reﬂectance measurements
at 354 and 388 nm wavelengths were extracted from the OMI
above-cloud aerosol product – OMACA (Jethva et al., 2018).
The proposed inversion algorithm was applied to OMI pix-
els identiﬁed with partially absorbing aerosols lofted above
clouds following a scheme adopted in the OMACA algorithm
(i.e., quality ﬂags 0: best and reliable; 1 and 2: use of high-
resolution satellite measurements is recommended).
3.2.2
Moderate Resolution Imaging Spectroradiometer
(MODIS)
The MODIS sensor launched on board Terra in 1999 and
Aqua in 2002 measures light reﬂected from Earth in a to-
tal of 36 spectral bands spanning the shortwave visible to the
infrared region of the spectrum. The TOA reﬂectances mea-
sured in these bands at spatial resolutions of 250 m (band
1–2), 500 m (band 3–7), and 1000 m (band 8–36) are used to
retrieve a variety of land, ocean, and atmospheric parameters.
In the present application, the MODIS Level 1b spectral re-
ﬂectance data in the 470 nm (band 3) and 860 nm (band 2)
wavelength bands and associated observed geometry at a
1 km spatial resolution were averaged over each successive
5 × 5 px grid box (∼5 × 5 km2 at nadir). The averaging was
performed over pixels identiﬁed as liquid water clouds with
conﬁdent retrieval of COD >3 extracted from the MODIS
1 km cloud optical depth dataset (MOD/MYD06_L2) (Plat-
nick et al., 2017).
Table 1 summarizes the datasets and characteristics of air-
borne and satellite sensors employed in this study.
3.3
Satellite–airborne sensor collocation
3.3.1
Spatiotemporal matching
Unlike sensors installed on a stationary ground station, the
airborne sensor ﬂies on a moving platform in both horizon-
tal and vertical dimensions, requiring continuous tracking
for spatially collocating with nearby satellite measurements.
During ORACLES-1 operation in late August and most of
September of 2016, the HSRL-2 ﬂew on board the ER-2
platform at a nearly constant altitude of ∼20 km, whereas
the 4STAR sun photometer was installed on P3-Orion air-
craft sampling the air mass at various altitudes from the near-
surface to above 6 km along the aircraft trajectory. During the
ORACLES-2 phase in August and September of 2017, both
airborne sensors ﬂew on the P3-Orion aircraft, proﬁling the
atmosphere between the near
