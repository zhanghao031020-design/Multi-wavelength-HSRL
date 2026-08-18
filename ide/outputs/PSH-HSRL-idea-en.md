# Paired-State Hygro-HSRL for Aerosol Water and Dry Extinction Profiles

**Method.** Paired-State Hygro-HSRL (PSH-HSRL)

## Motivation
A multiwavelength HSRL (High-Spectral-Resolution Lidar) measures aerosol extinction, backscatter, and depolarization at different heights. Those measurements can be precise and still be physically ambiguous: a change in particle size, refractive index, shape, dry mixture, or absorbed water can produce nearly the same optical vector. A regularized inversion may select one answer, but that does not prove the instrument observed enough independent information to distinguish dry aerosol from water.

Recent work shows the limit clearly. AEROCHEMPro adds multi-angle polarimetry because lidar alone is not expected to separate all chemical species. Other studies make static lidar inversion tractable by prescribing a bimodal size distribution, adding multiwavelength depolarization, or using fluorescence for class labels. These are useful, but they do not test whether the same dry aerosol observed before and after a humidity change supplies a new identifying signal.

The idea is timely because an existing 355-nm transmitter can support co-registered Raman water-vapor and temperature channels, while differentiable scattering models can calculate exactly which state directions each channel constrains. A chamber can now provide matched aerosol mixtures, controlled RH (relative humidity), and independent HTDMA (Hygroscopic Tandem Differential Mobility Analyzer), SMPS (Scanning Mobility Particle Sizer), nephelometer, and composition truth.

If the gap closes, the lidar can report vertical $\kappa $ hygroscopicity, aerosol liquid water, and humidity-corrected dry extinction only where the paired observation is identifiable, and emit a non-identifiable flag elsewhere. The same experiment also answers the hardware question directly: at the same detector and detected-photon budget, does adding RH/T state information help more than adding another static optical channel?

## Method
### M0_background
*Build and calibrate the co-registered optical and thermodynamic observation vector.*

1. Extend the High-Spectral-Resolution Lidar (HSRL) receiver by splitting the shared telescope return into the current channels and three synchronized Raman paths: 387 nm for nitrogen, 407 nm for water vapor, and two bands near 355 nm for temperature. Record every path on the same clock with time, range bin, channel name, photon count, laser energy, and detector state. Choose the filter and etalon only after measuring the actual laser linewidth, daytime background, and detector range. 【author decision: choose the passband that balances Raman throughput against elastic-light and sky-background rejection】
   - _Why:_ RH and temperature must describe the same range-volume and acquisition time as the aerosol optical vector.
2. Correct detector dead time and background, divide by pulse energy and range-squared spreading, and place every channel on one overlap-corrected height grid. Convert the 407/387-nm ratio to water-vapor mixing ratio, the rotational-Raman ratio to temperature, and the HSRL paths to extinction, backscatter, and depolarization. For every height and time, save a covariance matrix that combines photon-counting noise, electronics noise, and calibration uncertainty; keep a positive channel only when its signal-to-noise ratio (SNR) exceeds the default threshold of 3, choosing the final value from 2-5 using held-out chamber coverage.
   - _Why:_ A channel only adds information if its response and noise are known in the common sampling volume.

### M1_controlled_pairs
*Create independently verified aerosol pairs that isolate single-snapshot ambiguity.*

3. For one chamber sequence, keep the dry aerosol recipe fixed and change only relative humidity (RH). Store the raw and calibrated lidar vector together with temperature, size distribution, $\kappa $ from a Hygroscopic Tandem Differential Mobility Analyzer (HTDMA), scattering from a nephelometer, particle size from a Scanning Mobility Particle Sizer (SMPS), and composition from an aerosol mass spectrometer. Give every sequence a mixture and state identifier, regenerate each recipe in separate batches, and keep whole batches together when splitting development and test data.
   - _Why:_ The test needs the same dry mixture at different humidity states and ground truth that does not come from the lidar inversion.
4. Predict each chamber state's optical vector with Mie scattering for spherical fine particles and Modelled Optical Properties of Ensembles of Aerosol Particles (MOPSMAP) for nonspherical coarse particles. Compare two static vectors after scaling each channel by its measured covariance, and keep a pair only when the two vectors fall inside the same noise region even though independent $\kappa $ or dry-mixture truth differs. Freeze this rule before running the paired retrieval, and save the pair members, static distance, truth difference, and usable channels.
   - _Why:_ These deliberately difficult pairs isolate the ambiguity the new observation is meant to remove.

### M2_paired_inversion
*Jointly retrieve dry and water-responsive states and abstain when they are not identifiable.*

5. Create one differentiable model with dry size parameters, three dry optical-basis weights that sum to one, a nonspherical fraction, $\kappa $, and one loading value for each humidity state. Use $\kappa -Kohler$ growth and the matching spherical or nonspherical scattering calculation to predict every retained channel, and score predictions with the measured covariance. Remove the common multiplicative loading direction from paired log changes, enforce physical constraints, and use a No-U-Turn Sampler (NUTS) to return posterior samples for $\kappa $, aerosol water, dry extinction, and all nuisance quantities.

*Subsaturated kappa-Kohler growth factor used to map a dry radius to its humidified radius when Kelvin effects are negligible.*
$$ g(h,\kappa)=\left(1+\kappa\frac{h}{1-h}\right)^{1/3} \tag{1} $$


*Noise-weighted projection that removes a spectrally common multiplicative loading direction before comparing humidity states.*
$$ P_{\perp}=I-u\left(u^{\top}\Sigma_y^{-1}u\right)^{-1}u^{\top}\Sigma_y^{-1} \tag{2} $$

   - _Why:_ The shared dry state turns humidity into an intervention; separate loading terms stop concentration drift from being mistaken for water uptake.
6. At the center of the posterior, calculate how every paired channel changes with the normalized dry state and $\kappa $. Scale that sensitivity matrix by measured noise, use singular-value decomposition to obtain $I_{pair}$, and calculate $I_{static}$ from each snapshot in exactly the same coordinates. Set the acceptance threshold $\tau _{I}$ on held-out chamber batches using posterior coverage; an accepted cell returns $\kappa $, aerosol liquid water, dry extinction, intervals, $I_{pair}$, and flags, while a rejected cell returns a non-identifiable status and the state directions that failed.

*Local identifiability score: the weakest normalized state direction that the paired observation can distinguish above measured noise.*
$$ I_{\mathrm{pair}}=\sigma_{\min}\left(\Sigma_y^{-1/2}J_{\mathrm{pair}}\right) \tag{3} $$

   - _Why:_ The gate tests information supplied by the observation rather than confidence created by a strong prior.

### M3_hardware_design
*Compare thermodynamic state sensing with another static channel under the same hardware budget.*

7. List every receiver arrangement that the existing laser lines, beam splitters, polarization optics, and detector slots can support. Build its noise model from measured throughput, keep detector count fixed, and thin photon counts reproducibly until each comparison has the same total detected count. For every difficult chamber pair, compare the paired RH/T arrangement with each extra static channel using $\Delta U, \kappa $ error, dry-extinction error, and the information lost when one channel is removed; return the set of arrangements that are not worse on all criteria.

*Equal-budget hardware utility contrast between thermodynamic paired observations and one additional static optical channel.*
$$ \Delta U=\log\det\left(H_{\mathrm{pair}}+\Lambda\right)-\log\det\left(H_{\mathrm{static+}}+\Lambda\right) \tag{4} $$

   - _Why:_ This comparison directly tells the hardware team which use of the same budget adds more application information.

### M4_field_transfer
*Match atmospheric states without circularity and propagate pairing uncertainty.*

8. Find aerosol-layer boundaries from the calibrated backscatter profile, move each layer forward with collocated Doppler wind or ERA5 wind fields, and connect two observations when their predicted air volumes overlap. Score each connection using travel mismatch, layer-thickness change, depolarization continuity, and quality flags only. Use `tau_track = 0.8` initially, select the final value from 0.7-0.9 against independently labeled continuity cases, and resolve equal scores by earlier time and then smaller travel mismatch.
   - _Why:_ Pair selection must be independent of the answer that the paired inversion will later produce.
9. Run the paired inversion on the initial connection graph, calculate how likely each connected pair is to share the same dry basis and size state, remove connections that fail the calibrated continuity rule, and run the inversion again. Stop when the connections no longer change or after 2 rounds, checking 3 rounds on held-out labels; if the connection set repeats or oscillates, return `pairing_nonconvergent` and no aerosol product.
   - _Why:_ False parcel correspondence is a major field failure mode, so pairing uncertainty must reach the final product decision.

### M5_validation
*Test whether the chamber result survives in independently observed ambient boundary layers.*

10. At an Aerosol, Clouds and Trace Gases Research Infrastructure / European Aerosol Research Lidar Network (ACTRIS/EARLINET) site, align accepted lidar cells with Aerosol Robotic Network (AERONET) columns, radiosonde humidity and temperature, and surface HTDMA/SMPS measurements. Keep only boundary-layer periods whose mixing indicators support comparison with the surface references. Compare paired and static $\kappa $ error, dry-extinction error, interval coverage, and accepted fraction, and repeat after RH-label permutation, replacement by measured HTDMA $\kappa $, and the equal-count extra-static-channel control; report results separately by RH span, mixture, SNR, and tracking confidence, and make no claim for rejected layers.
   - _Why:_ The chamber finding must transfer to real air, while the claim remains limited to layers for which parcel continuity can be checked.

