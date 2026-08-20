# Null-Space-Gated 1064-nm HSRL for Identifiable Aerosol Retrieval

**Method.** Robust Conditional Channel Value HSRL (RCCV-HSRL)

## Motivation
**Problem framing.** The structural problem is not merely that aerosol inversion is numerically unstable. A regularizer can return a smooth, repeatable size distribution even when the measurements do not distinguish it from another physically different distribution. In the classical 3beta+2alpha configuration, fine/coarse mixture, effective radius, refractive index, and particle shape can occupy the same weak directions of the optical-to-microphysical map; posterior narrowing can therefore reflect a prior or lookup-table restriction rather than new sensor information.

The user's instrument creates an unusually clean scientific test because beta1064 already belongs to the baseline while the new molecular separation adds direct alpha1064. The comparison can hold wavelengths, beta1064, forward kernels, prior, vertical coupling, and code fixed, revealing only alpha1064. The closest ACDL work instead changed the optical basis to 532/1064/1572 nm 3beta+3alpha, while the 2026 spheroid information-content study analyzes 3beta+2alpha+3delta without direct longwave extinction (semanticscholar:21d1e12e62ecd16cd9786cfd24f765e2c8aff4f7; semanticscholar:3c69a98c9cd352367ed5b79a28bf9dda07ad3f8d).

The remaining difficulty is that an installed channel can be informative under the nominal scattering model yet harmful when calibration drift, cross-talk, or particle-shape mismatch shifts its likelihood. RCCV-HSRL asks a stronger product-level question: after conditioning correlated channel noise, does revealing alpha1064 reduce squared retrieval risk for every declared calibration and particle model, or is its apparent gain a model-specific artifact?

**Why now.** The gap is timely because three recent strands have nearly met: ACDL now demonstrates operational 3beta+3alpha regularized retrieval, a 2026 spheroid lookup table explicitly analyzes the information in 3beta+2alpha+3delta, and 2025 dust and Bayesian studies expose shape-model disagreement and posterior non-uniqueness (semanticscholar:21d1e12e62ecd16cd9786cfd24f765e2c8aff4f7; semanticscholar:3c69a98c9cd352367ed5b79a28bf9dda07ad3f8d; semanticscholar:4da7612bdd6f94e88cd0dced93dbf12e730994b0; openalex:W4412463310). The user's co-registered molecular and combined channels now make a true held-out alpha1064 experiment possible, while measured raw-count covariance and existing miepython, GRASP, T-matrix, OPAC, and AERONET resources make the cross-model stress test implementable without another wavelength or Raman receiver.

**Why prior work stopped.**
- `semanticscholar:21d1e12e62ecd16cd9786cfd24f765e2c8aff4f7` (Atmospheric Measurement Techniques 2025): The ACDL study regularized aerosol size and integral-product retrieval from beta and alpha at 532, 1064, and 1572 nm and found enhanced coarse-particle sensitivity from the longest wavelength.
  - _Did not do_: It did not keep the classical 355/532/1064 3beta+2alpha vector fixed, hold out alpha1064, or estimate whether one installed channel reduces product risk under calibration and particle-model misspecification.
  - _Structural reason_: Its objective was full-vector retrieval under a selected forward model, not causal attribution of one channel under an independently fixed deployment uncertainty set.
- `semanticscholar:3c69a98c9cd352367ed5b79a28bf9dda07ad3f8d` (Remote Sensing 2026): The spheroid study built and analyzed an information-rich lookup table for nonspherical aerosol retrieval from 3beta+2alpha+3delta observations.
  - _Did not do_: It did not observe alpha1064, compare matched with-channel and without-channel products, or validate a channel-value prediction on field retrievals.
  - _Structural reason_: The measurement vector lacked the longwave extinction observation needed for a direct counterfactual test, and the retrieved evidence remains abstract-level for this audit.
- `semanticscholar:4da7612bdd6f94e88cd0dced93dbf12e730994b0` (Atmospheric Chemistry and Physics 2025): The dust study compared multiple nonspherical scattering models using extinction, backscatter, and depolarization and documented persistent disagreement for larger particles.
  - _Did not do_: It did not turn cross-model disagreement into an outer stress-test set that decides whether alpha1064 may alter an operational product.
  - _Structural reason_: Model choice was treated as a retrieval sensitivity result rather than as the adversarial deployment condition in a channel-value decision.
- `openalex:W4412463310` (Inverse Problems 2025): The Bayesian inverse-problem study represented multiple particle properties compatible with noisy lidar observations and propagated posterior uncertainty.
  - _Did not do_: It did not withhold one physical channel under identical inference machinery or estimate a worst-model risk change that can reject an apparently informative update.
  - _Structural reason_: Posterior uncertainty within one specified observation model does not by itself separate sensor contribution from model misspecification or prior-driven contraction.

**What changes when the gap closes.** The extra receiver gains a product- and altitude-resolved justification rather than an average signal-to-noise argument: alpha1064 can be certified for coarse-mode volume or effective radius in some mixed or marine layers and explicitly rejected in redundant or bias-dominated layers. This also converts direct optical outputs such as the 1064-nm lidar ratio and longwave extinction Angstrom curvature into defensible constraints on downstream fine/coarse mixture, aerosol typing, coarse loading, and eventually PM10, while exposing the assumptions required for each product. The result directly extends the retrieval regimes left unresolved by the ACDL, spheroid, and multi-model dust studies.

## Method
**Pipeline.** RCCV-HSRL begins with the exact operational 3beta+2alpha retrieval and treats measured alpha1064 as a held-out observation rather than an automatic input. It estimates the joint channel covariance, conditions away information correlated with y0, and then replays the fixed operational update under an outer set of measured calibration states and spherical/nonspherical scattering models. Paired baseline and updated losses produce $`DeltaR_{1064}(q,z)`$, whose worst-model sign decides whether alpha1064 may alter each released product. Synthetic truth and independent field products test whether this certificate predicts realized error and coverage rather than merely posterior narrowing.

### M0_background
*Build the fixed instrument, physics, and y0 inversion that every comparison shares.*

1. **Calibrate the joint observation model** (`S1`)
   - Create a calibration table keyed by native range bin, observed count level, and calibration-state ID. Each row stores background-, dead-time-, energy-, overlap-, and gain-corrected molecular/combined residual vectors for y0 and s; estimate the block covariance R = [[R00,R0s],[Rs0,Rss]] from repeated matched clear-air observations with a positive-semidefinite shrinkage covariance estimator, and persist the four blocks plus sample count, condition number, and quality flags. Retain every state passing the instrument's existing calibration quality control as a distinct outer member rather than averaging states before the later stress test.
   - _Why:_ Shared noise must be conditionally removed before alpha1064 can be credited with independent information.
2. **Declare nominal and outer physics models** (`S2`)
   - Define one canonical particle-state record with fine/coarse lognormal mode volume, median radius and width, complex refractive index, and shape-family identifier. Implement adapters that map the same record into miepython, GRASP, and T-matrix calls, convolve their monochromatic optical coefficients with the measured channel spectral responses, and return F0(x) and Fs(x) in the exact units and ordering of y0 and s. Freeze the operational adapter as nominal; enumerate the Cartesian product of the retained calibration states and the three named physics adapters as the outer model set M, recording model ID and every input state with each forward result.
   - _Why:_ The value certificate must expose particle-model mismatch rather than silently marginalizing it away with the same model used for inference.
3. **Run the unchanged baseline inversion** (`S3`)
   - Wrap the existing operational inversion behind an interface `invert_y0(y0,R00,nominal_model,prior,vertical_config)` that returns an N-by-D state-sample array, normalized sample weights, diagnostics, and a table of product functions $q_{z}(x)$. Run it without s for every declared acceptance-window width, accepted-solution count, and tie policy already used by the laboratory; keep each setting as a labeled sensitivity arm rather than pooling incompatible samples. Reject an arm before channel scoring when the baseline engine's own convergence or effective-sample diagnostic fails, and serialize a0(y0), posterior samples, weights, product values, and complete configuration metadata.
   - _Why:_ An identical baseline is the controlled object that separates hardware value from changes in regularization or architecture.

### M1_conditional_channel
*Extract the part of $\alpha 1064$ that is genuinely new after conditioning on y0.*

4. **Form the conditional alpha1064 channel** (`S4`)
   - For every baseline sample and outer model, evaluate F0 and Fs, solve R00 u = y0-F0(x) by a Cholesky or symmetric-indefinite linear solve, and store the conditional mean Fs(x)+Rs0 u. Compute the Schur complement $S_{s}|0 =$ Rss-Rs0 $R00^{-1}R0s$ with linear solves rather than an explicit inverse; symmetrize it, verify positive semidefiniteness, and attach a failure flag if the calibrated covariance is invalid. The output tensor is indexed by model ID, posterior sample, altitude product, and channel component and contains the conditional mean plus $S_{s}|0$ needed by S5.

*Conditional alpha1064 prediction after accounting for the baseline-channel residual carried by correlated noise.*
$$ \mu_{s\mid 0}^{(m)}(x)=F_s^{(m)}(x)+R_{s0}R_{00}^{-1}\left(y_0-F_0^{(m)}(x)\right) \tag{1} $$


*Schur-complement variance of the genuinely new random information in alpha1064.*
$$ S_{s\mid 0}=R_{ss}-R_{s0}R_{00}^{-1}R_{0s} \tag{2} $$

   - _Why:_ This is the mathematical correction that prevents correlated y0 information from being counted twice.

### M2_robust_release
*Estimate worst-model product risk, compare occupied utility baselines, and release only certified products.*

5. **Estimate robust product risk** (`S5`)
   - For each outer model m, draw truth-state indices from its y0-compatible weighted ensemble, draw conditional random errors from $S_{s}|0$, and generate hypothetical $s_{m}$ with that model's calibration and Fs. Feed each $s_{m}$ to the unchanged nominal conditional updater, compute the updated weighted product mean a1, and write one paired record containing truth q, baseline estimate a0, updated estimate a1, baseline squared loss, updated squared loss, model ID, product ID, and altitude. Average the paired loss difference within each model to obtain $DeltaR_{m}$, retain its paired-bootstrap uncertainty as metadata, and set $DeltaR_{1064}$ to the minimum point estimate across the declared model IDs; the release decision remains the sign specified by the method.

*Paired product-risk improvement under one independently declared calibration and scattering model.*
$$ \Delta R_m(q,z)=\mathbb{E}_m\!\left[(q-a_0(y_0))^2-(q-a_1(y_0,s_m))^2\mid y_0\right] \tag{3} $$


*Worst-declared-model channel-value certificate used for product release.*
$$ \Delta R_{1064}(q,z)=\min_{m\in\mathcal{M}}\Delta R_m(q,z) \tag{4} $$

   - _Why:_ The worst-model paired loss is the load-bearing artifact that can identify a nominally informative but deployment-harmful channel.
6. **Compute occupied-method baselines** (`S6`)
   - Using the same baseline samples, conditional channel predictions, and product table, compute two non-gating columns: goal-oriented posterior-variance reduction under the nominal model and the local covariance variance-minus-bias approximation. Store both beside $DeltaR_{1064}$ with identical product, altitude, and arm keys, and assert in the pipeline schema that downstream release code may read only $DeltaR_{1064}$; this makes accidental use of an occupied proxy testable in code review and output provenance.
   - _Why:_ The comparison proves whether robust cross-model risk adds anything beyond known GO-OED or a sensitivity proxy.
7. **Release products conditionally** (`S7`)
   - After the certificate table is frozen, load measured s and evaluate the nominal p(s|x,y0) for every baseline sample. For each product-altitude key with $DeltaR_{1064}>0$, normalize those likelihood-weighted sample weights and compute the augmented marginal product distribution; otherwise copy the baseline product weights unchanged. Store a separate weight vector and posterior summary per product because different products can receive different release decisions, and do not present the collection as one common joint state posterior; emit value, uncertainty, decision, outer worst-model ID, and provenance flag for every product-height cell.

*Product-specific release rule: update only when robust channel value is positive.*
$$ p_{\mathrm{out}}(q)=\mathbb{1}[\Delta R_{1064}>0]p(q\mid y_0,s)+\mathbb{1}[\Delta R_{1064}\leq0]p(q\mid y_0) \tag{5} $$

   - _Why:_ Differentiated treatment converts the scientific diagnostic into an operational algorithm while preserving a safe baseline.

### M3_validation
*Falsify the risk certificate on synthetic truth, independent field products, and optional spectral depolarization.*

8. **Test on controlled aerosol truth** (`S8`)
   - Generate a controlled truth table by sampling the declared OPAC/AERONET state library under every outer model, converting optical signals to the instrument observation space with the joint covariance and calibration state, and withholding the generating model label from the nominal inversion. Run the four named arms with identical y0 inputs and write one evaluation row per truth/product/altitude/arm containing point estimate, interval, squared error, CRPS or log predictive density, interval-coverage indicator, $DeltaR_{1064}$, nominal utility scores, and outer model ID. Aggregate only after preserving these paired keys so the gate's ranking can be compared with realized product improvement.
   - _Why:_ Known truth isolates realized product risk from posterior confidence and directly exercises the negative-control prediction.
9. **Transfer to independent field products** (`S9`)
   - Convert each lidar posterior into the reference instrument's estimand before comparison: vertically integrate concentration products over the lidar-selected isolated layer or full column for AERONET Version 3 Level 2, while comparing native altitude bins only with a vertically resolved in-situ profile. 【author decision: predeclare the time offset, horizontal/air-mass matching rule, isolated-layer criterion, and vertical reference instrument from the actual site geometry and acquisition cadence.】 Join lidar and reference records under that rule, preserve unmatched cases, and output paired product error, interval coverage, aerosol class, native altitude, $\alpha 1064$ SNR, and certificate sign.
   - _Why:_ Real transfer prevents the held-out diagnostic from remaining a synthetic-only result or mismatching column and layer estimands.
10. **Condition on optional spectral depolarization** (`S10`)
   - When $\delta 355$ and $\delta 1064$ exist, append them to the baseline observation schema, re-estimate the enlarged R00 and cross-covariance with s from co-registered calibration records, extend F0 adapters to emit the two depolarization ratios, and rerun S3-S9 without changing M or the release rule. Store paired $1\delta -versus-3\delta $ certificates under the same product and altitude keys so the remaining alpha1064 value is measured after shape information has already entered y0.
   - _Why:_ This establishes whether alpha1064 remains independently valuable after the final hardware configuration already constrains particle shape.

## Reviewer concerns
- **Concern [non_blocking]:** Paper-pointed threat: arxiv:2411.07532v1 (collision_hits). Goal oriented optimal design of infinite-dimensional Bayesian inverse problems using quadratic approximations already minimizes posterior variance of a nonlinear quantity of interest under Gaussian inverse-problem assumptions and names a Gq-optimality criterion. It therefore subsumes the candidate's product-specific cqs-squared-over-vs variance-reduction term and makes that term, its Gq name, and generic sensor-value framing unavailable as novelty; the candidate stands only on the conditional HSRL held-out experiment plus a model-misspecification risk term that can make channel value negative and alter product release.
  - **Response:** The Phase 3 revision removes generic goal-oriented information gain from the novelty claim: `core_mechanism` makes arxiv:2411.07532v1 an explicit baseline and defines $`DeltaR_{1064}`$ as worst-declared-model paired deployment risk with a fixed operational inversion. `core_mechanism_steps` also prevents the local Gq-style expression from controlling product release, so the candidate survives only if negative cross-model channel value is empirically real.
  - *Fields changed to address:* `core_mechanism`, `core_mechanism_steps`, `core_mechanism_reasoning`, `differentiation_from_lit`
- **Concern [non_blocking]:** Un-retrieved mechanism family flagged by the audit (parametric knowledge, not in the retrieved pool): Atmospheric data-assimilation observation-impact diagnostics and degrees-of-freedom-for-signal; scoop-check vocabulary: forecast sensitivity to observations, observation impact diagnostic, degrees of freedom for signal. — novelty vs this family is UNVERIFIED; run a targeted scoop-check on that vocabulary before investing.
  - **Response:** A targeted scoop-check must determine whether observation-impact or degrees-of-freedom-for-signal methods already condition a correlated held-out observation, evaluate an independently fixed model-misspecification set, and use worst-model product risk to suppress a released retrieval. If that full combination exists, the transferable delta collapses and the work should be framed as an HSRL application rather than a new method.
  - *Fields changed to address:* `core_mechanism`, `core_mechanism_steps`, `core_mechanism_reasoning`, `differentiation_from_lit`
- **Concern [non_blocking]:** Gap-closure reject-check borderline on gap 1 (C02 (Design a Confound-Isolating Diagnostic)): A diagnostic that only re-confirms a shortcut already known in advance, surfacing no previously unmeasurable failure, is read as confirmatory rather than as a contribution.
  - **Response:** The defense is the controlled artifact in `core_mechanism`: identical y0 inference, beta1064, prior, and code, with alpha1064 alone revealed through p(s|x,y0), plus independent truth and field transfer. The headline must be a previously unmeasurable sign reversal between nominal GO-OED value and cross-model realized product risk; merely showing that more extinction information helps would trigger the confirmatory-diagnostic concern.
  - *Fields changed to address:* `core_mechanism`, `core_mechanism_steps`, `core_mechanism_reasoning`, `differentiation_from_lit`
- **Concern [non_blocking]:** Gap-closure reject-check borderline on gap 2 (C04 (Decompose for Differentiated Treatment)): Presenting a sensitivity or redundancy proxy as the novelty invites the verdict that it rediscovers known mixed-precision or low-rank results unless it is sharply differentiated from the obvious prior; Bolting together established components (distillation plus pruning plus calibration) without an error bound or artifact specific to the new setting reads as incremental even when the target applicatio
  - **Response:** The partition is not a sensitivity proxy: `core_mechanism_steps` estimates paired squared-product losses for each declared calibration/physics model and uses their minimum, while GO-OED and the local covariance score are non-gating baselines. The uniform y0-only and unconditional-alpha1064 arms independently identify whether differentiated release adds value, satisfying the C04 requirement that the decomposition and treatment be tested rather than asserted together.
  - *Fields changed to address:* `core_mechanism`, `core_mechanism_steps`, `core_mechanism_reasoning`, `differentiation_from_lit`

