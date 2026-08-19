# Paired-State Hygro-HSRL for Aerosol Water and Dry Extinction Profiles

**Method.** Paired-State Hygro-HSRL (PSH-HSRL)

## Motivation
**Problem framing.** The general problem is not simply an ill-conditioned inversion; it is an observation-design failure. For a single atmospheric state, changes in dry size distribution, complex refractive index, particle shape, mixture fraction, and absorbed water can compensate across wavelength, so a precise optical vector can still map to several physically different aerosol states. In this class of inverse problems, regularization can select one answer and narrow its numerical uncertainty without adding the missing physical contrast.

The recent frontier makes the boundary visible. AEROCHEMPro combines lidar with multi-angle polarimetry because lidar alone does not separate all chemical species (openalex:W7134891322; openalex:W7135230961). Range-resolved size retrieval imposes a bimodal family and still admits comparable fits from different parameters (openalex:W7165732846), while fluorescence and depolarization improve class typing but do not yield quantitative dry-versus-water separation in mixtures (openalex:W7167737967). The hardware question is therefore whether a new receiver channel changes the rank and conditioning of the physical observation operator under realistic mixtures, not whether it lowers residual error inside a favored particle model.

**Why now.** This gap is timely because four pieces have converged: multiwavelength HSRL now supplies stable extinction/backscatter/depolarization profiles; Raman receivers can co-register water vapor and temperature with the same 355-nm transmitter; modern differentiable Mie/MOPSMAP or GRASP-compatible forward models expose channel Jacobians; and 2026 studies now attempt real chemical profiling, nonspherical 3-beta + 2-alpha + 3-delta inversion, fluorescence typing, and optical-to-microphysical conversion (openalex:W7135230961; openalex:W7165025018; openalex:W7167737967; openalex:W7164559395). These advances make it possible to test hardware configurations by measured identifiability and independent chamber truth instead of by simulated retrieval error alone.

**Why prior work stopped.**
- `openalex:W7134891322` (arXiv 2026-03): AEROCHEMPro/GRASP combined multispectral lidar and multi-angle polarized radiances to retrieve three aerosol modes, six chemical species, and associated water profiles.
  - _Did not do_: It did not test whether a controlled humidity transition can make dry state and water uptake identifiable from active observations without the polarimeter.
  - _Structural reason_: Its observation design supplied the missing constraints through angular passive polarization, so thermodynamic state variation and active-only Jacobian rank were outside its mechanism.
- `openalex:W7135230961` (arXiv 2026-03): The airborne study applied AEROCHEMPro to collocated three-wavelength HSRL-2 and nine-band Research Scanning Polarimeter measurements.
  - _Did not do_: It did not isolate which active channels identify dry composition versus aerosol water or compare them with an equal-budget RH/T observation.
  - _Structural reason_: Its scientific objective was active-passive chemical retrieval, not causal attribution of information to a hardware channel or atmospheric state transition.
- `openalex:W7165732846` (arXiv 2026-06): The Saharan-dust study retrieved range-resolved particle-size distributions by fitting a prescribed bimodal lognormal model to multiwavelength lidar data.
  - _Did not do_: It did not share a dry latent state across measured humidity conditions or separate hygroscopic growth from concentration and refractive-index compensation.
  - _Structural reason_: The static observation was made solvable by spherical-particle, refractive-index, and distribution-family assumptions rather than by acquiring a new identifying contrast.
- `openalex:W7167737967` (arXiv 2026-07): The Thessaloniki study combined fluorescence, Raman, and depolarization measurements to improve vertical typing of smoke, dust, continental aerosol, and pollen.
  - _Did not do_: It did not retrieve quantitative kappa, aerosol liquid water, or dry extinction from matched thermodynamic states in optically degenerate mixtures.
  - _Structural reason_: Fluorescence adds a biochemical class cue, whereas dry-versus-water separation requires a controlled state change and a shared-state physical inversion.

**What changes when the gap closes.** The instrument can report vertical aerosol liquid water and humidity-corrected dry extinction with a defensible non-identifiable flag, enabling the AOD-to-surface-PM relationship to distinguish vertical humidification from dry loading (directly relevant to openalex:W7160637612). It also replaces fixed aerosol-type conversion factors such as those in openalex:W7164559395 with state-conditioned products and gives hardware engineers an information-per-budget criterion for choosing Raman thermodynamic channels versus another static optical channel.

## Method
**Pipeline.** PSH-HSRL first extends a conventional multiwavelength HSRL receiver with co-registered water-vapor and temperature Raman channels and calibrates a joint observation covariance. A controlled chamber campaign creates aerosol mixtures that are indistinguishable in a static HSRL snapshot but are observed at multiple RH states with independent microphysical truth. The inversion shares the dry aerosol state across those observations, models humidification through kappa-Kohler physics, projects out common loading changes, and reports products only when the measured paired Jacobian is identifiable. An equal-budget channel counterfactual and a field parcel-matching stage then test whether the thermodynamic observation justifies the hardware outside the chamber.

### M0_background
*Build and calibrate the co-registered optical and thermodynamic observation vector.*

1. **Add co-registered thermodynamic channels** (`S1`)
   - Split the common telescope return with dichroics into the existing HSRL branches plus photon-counting branches centered on the 387-nm nitrogen Raman line, the 407-nm water-vapor Raman line, and two rotational-Raman bands around 355 nm. Time-tag every detector on the same range clock and store raw counts as `{time, rangeBin, channelId, counts, laserEnergy, detectorState}` so the optical and thermodynamic channels share one sampling volume. Select the interference-filter/Fabry-Perot stack only after measuring laser linewidth, daytime sky background, and detector dynamic range. 【author decision: choose passband and suppression by trading Raman throughput against elastic/background rejection for the existing transmitter and detector】
   - _Why:_ The mechanism requires RH and temperature in exactly the range-volume whose aerosol optical vector is inverted.
2. **Calibrate the joint observation model** (`S2`)
   - Apply dead-time correction and background subtraction to raw counts, normalize by laser energy and range squared, and map all channels onto the common overlap-corrected grid. Retrieve water-vapor mixing ratio from the calibrated 407/387-nm count ratio, temperature from the two rotational-Raman bands, and aerosol extinction/backscatter/depolarization from the HSRL branches. Build $\Sigma y(range,time)$ from Poisson count variance, electronic noise, and bootstrap variation of overlap, transmission, and polarization calibration; retain a positive channel only when its calibrated SNR exceeds qSNR = 3, with qSNR selected from 2-5 by held-out chamber posterior coverage.
   - _Why:_ Information rank is meaningful only relative to measured channel noise and a common sampling volume.

### M1_controlled_pairs
*Create independently verified aerosol pairs that isolate single-snapshot ambiguity.*

3. **Construct paired chamber truth** (`S3`)
   - For each chamber run, fix one dry aerosol recipe, record its generator settings and dry mass fractions, and sweep RH while holding the recipe unchanged. Write one sequence record containing raw/calibrated lidar vectors, RH, temperature, size distribution, HTDMA-derived $\kappa $, nephelometer scattering, and aerosol-mass-spectrometer composition, all keyed by `mixtureId` and `stateId`; repeat recipes across independently regenerated batches so batch drift is observable. Split train/calibration/test data by regenerated batch rather than by individual RH state.
   - _Why:_ C02 requires same-source controlled instances and an oracle independent of the retrieval under test.
4. **Find snapshot-degenerate mixtures** (`S4`)
   - Evaluate the calibrated Mie model for spherical fine modes and MOPSMAP for nonspherical coarse modes on the chamber state grid, then whiten every static-vector difference with the measured $\Sigma y$. Form a confound-isolating pair only when its static vectors occupy the same calibrated noise ellipsoid while its independent HTDMA $\kappa $ or dry mixture weights differ; keep the noise-ellipsoid criterion fixed before examining paired-state retrieval results. Store `{pairId, memberIds, whitenedStaticDistance, truthDifference, eligibleChannels}` as the test partition.
   - _Why:_ The test must isolate structural ambiguity rather than reward a method on easy, already separable aerosols.

### M2_paired_inversion
*Jointly retrieve dry and water-responsive states and abstain when they are not identifiable.*

5. **Fit the shared dry-state posterior** (`S5`)
   - Implement a differentiable forward operator whose state contains `dryModeParameters`, `dryBasisSimplex`, `nonsphericalFraction`, $\kappa $, and `logLoadingByState`. Apply $\kappa -Köhler$ growth to each dry mode, use the selected Mie/MOPSMAP kernel to predict every optical channel, and evaluate a Gaussian likelihood with $\Sigma y$; impose nonnegativity and simplex constraints explicitly. Compute the common loading direction on positive retained channels, apply the noise-weighted $P\bot $ projection to paired log differences, and sample the constrained posterior with a No-U-Turn Sampler so the output contains draws rather than only a point estimate.

*Subsaturated kappa-Kohler growth factor used to map a dry radius to its humidified radius when Kelvin effects are negligible.*
$$ g(h,\kappa)=\left(1+\kappa\frac{h}{1-h}\right)^{1/3} \tag{1} $$


*Noise-weighted projection that removes a spectrally common multiplicative loading direction before comparing humidity states.*
$$ P_{\perp}=I-u\left(u^{\top}\Sigma_y^{-1}u\right)^{-1}u^{\top}\Sigma_y^{-1} \tag{2} $$

   - _Why:_ Sharing the dry state makes humidity an identifying intervention instead of two unrelated static retrievals.
6. **Gate products by identifiability** (`S6`)
   - At the posterior median, differentiate the stacked paired forward operator with respect to the chamber-standardized dry state `xDry` and $\kappa $, whiten the Jacobian by the Cholesky factor of $\Sigma y$, and compute Ipair by singular-value decomposition; compute Istatic from each member with the same scaling. Calibrate $\tau I$ on held-out chamber batches so accepted cells serialize $\kappa $, `liquidWater`, `dryExtinction`, intervals, Ipair, and `qualityFlags`; rejected cells serialize `status: nonIdentifiable`, Ipair, `failedDirections`, and `qualityFlags`.

*Local identifiability score: the weakest normalized state direction that the paired observation can distinguish above measured noise.*
$$ I_{\mathrm{pair}}=\sigma_{\min}\left(\Sigma_y^{-1/2}J_{\mathrm{pair}}\right) \tag{3} $$

   - _Why:_ A narrow posterior caused by a strong prior must not be confused with information supplied by the hardware.

### M3_hardware_design
*Compare thermodynamic state sensing with another static channel under the same hardware budget.*

7. **Run the equal-budget hardware counterfactual** (`S7`)
   - Enumerate receiver allocations allowed by the existing laser lines, dichroics, polarization analyzers, and detector slots. For each allocation, construct a matched-noise observation model from measured throughput and covariance; equalize total detected counts by calibrated binomial thinning and hold detector count fixed. Compute the regularized information matrices for the paired RH/T arm and each extra-static-channel arm on every pre-registered difficult pair, report $\Delta U, \kappa $ error, dry-extinction error, and delete-one-channel information loss, and select the nondominated implementable configuration rather than a single weighted score.

*Equal-budget hardware utility contrast between thermodynamic paired observations and one additional static optical channel.*
$$ \Delta U=\log\det\left(H_{\mathrm{pair}}+\Lambda\right)-\log\det\left(H_{\mathrm{static+}}+\Lambda\right) \tag{4} $$

   - _Why:_ This converts the application into a causal hardware-selection result and avoids merely re-confirming known hygroscopic growth.

### M4_field_transfer
*Match atmospheric states without circularity and propagate pairing uncertainty.*

8. **Initialize atmospheric state pairs** (`S8`)
   - Segment aerosol layers from quality-controlled backscatter gradients, advect each layer centroid with collocated Doppler wind when available and ERA5 wind otherwise, and build a directed candidate graph between observations whose predicted volumes overlap. Score an edge from advection residual, layer-thickness change, depolarization continuity, and quality flags only; accept edges above `tau_track = 0.8`, select `tau_track` from 0.7-0.9 by F1 against in-situ continuity labels, and break ties by earliest time then smallest advection residual.
   - _Why:_ Field pairing must not consume the dry-state posterior that it is supposed to enable.
9. **Refine or reject field pairs** (`S9`)
   - Run the paired posterior on the S8 graph, compute for each edge the posterior probability that both members share the same dry basis and size state, prune edges that fail the calibrated continuity rule, and rerun the posterior. Stop when membership is unchanged or after Rpair = 2 rounds; compare Rpair = 3 on held-out continuity labels, and emit `pairing_nonconvergent` plus no aerosol product when memberships repeat or oscillate.
   - _Why:_ The largest field risk is false parcel correspondence, so uncertainty in pairing must propagate to the product decision.

### M5_validation
*Test whether the chamber result survives in independently observed ambient boundary layers.*

10. **Validate transfer to ambient profiles** (`S10`)
   - Co-register accepted lidar cells with Aerosol Robotic Network column retrievals, radiosonde RH/T, and surface HTDMA/SMPS records, retaining only boundary-layer episodes whose mixing diagnostics support vertical coupling. For paired and static retrievals, compute $\kappa $ error, dry-extinction error, interval coverage, accepted-cell fraction, and their change under RH-label permutation, HTDMA replacement, and the equal-budget static-channel arm; stratify results by RH span, aerosol mixture, SNR, and tracker confidence without extrapolating to rejected layers.
   - _Why:_ The controlled diagnostic must survive outside the chamber and its claims must remain scoped to observable coupled layers.

## Reviewer concerns
- **Concern [non_blocking]:** Un-retrieved mechanism family flagged by the audit (parametric knowledge, not in the retrieved pool): The pool did not cover the older aerosol hygroscopic-enhancement literature; run a dedicated scoop check for the families 'Raman-lidar aerosol hygroscopic growth factor f(RH)', 'multiwavelength lidar hygroscopicity retrieval', and 'humidified nephelometer/HTDMA optical closure' before hardware investment. — novelty vs this family is UNVERIFIED; run a targeted scoop-check on that vocabulary before investing.
  - **Response:** A targeted scoop check must determine whether earlier Raman-lidar f(RH) or multiwavelength hygroscopicity methods already share one dry latent state across RH, remove loading as a nuisance, gate products by the paired Jacobian, and compare against an equal-budget extra static channel. The candidate's novelty survives only if that full combination, especially the hardware counterfactual and non-identifiable product gate, is absent; the current zero-hit collision result is not evidence because the connectors were degraded.
  - *Fields changed to address:* `core_mechanism`, `falsification_prediction`
- **Concern [non_blocking]:** Gap-closure reject-check borderline on gap 1 (C02 (Design a Confound-Isolating Diagnostic)): A diagnostic that only re-confirms a shortcut already known in advance, surfacing no previously unmeasurable failure, is read as confirmatory rather than as a contribution.
  - **Response:** The revised core mechanism makes the primary result $\Delta U$ under equal detector and photon budgets, not the already-known observation that particles grow with RH. The falsification paragraph adds the extra-static-channel control while retaining independent chamber truth, RH-label permutation, and real-atmosphere transfer, so a null result directly rejects the hardware argument.
  - *Fields changed to address:* `core_mechanism`, `falsification_prediction`

