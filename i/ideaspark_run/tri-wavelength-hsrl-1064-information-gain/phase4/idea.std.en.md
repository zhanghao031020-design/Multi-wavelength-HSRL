# Null-Space-Gated 1064-nm HSRL for Identifiable Aerosol Retrieval

**Method.** Robust Conditional Channel Value HSRL (RCCV-HSRL)

## Motivation
Aerosol retrieval from HSRL (High Spectral Resolution Lidar) is difficult for a deeper reason than numerical instability. Several different particle-size distributions, refractive indices, and shape assumptions can fit the same small set of optical measurements. A regularizer may return a smooth answer even when the measurements did not actually identify that answer. The usual 355/532/1064 nm system already measures backscatter at all three wavelengths but normally has direct extinction only at 355 and 532 nm.

The new 1064-nm molecular channel adds direct $\alpha 1064$, while $\beta 1064$, the wavelengths, the prior, and the inversion code can remain unchanged. This makes a controlled channel test possible. Recent ACDL work used $\beta $ and $\alpha $ at 532, 1064, and 1572 nm and found strong longwave sensitivity to coarse particles, but it did not isolate the value of $\alpha 1064$ in the standard wavelength triplet. Other recent studies analyze $3\beta +2\alpha +3\delta $ information, scattering-model disagreement, or Bayesian uncertainty, but do not ask whether one installed channel lowers real product error under several plausible instrument and particle models.

RCCV-HSRL (Robust Conditional Channel Value HSRL) first removes the part of $\alpha 1064$ noise that is correlated with the baseline channels. It then freezes the operational inversion and tests the same $\alpha 1064$ update under every declared calibration state and spherical or nonspherical scattering model. For product q at height z, $`DeltaR_{1064}(q,z)`$ is the smallest risk improvement across that model set. A positive value allows $\alpha 1064$ to update that product; a non-positive value keeps the original result.

If this works, the extra receiver receives a product- and height-specific justification instead of an average signal-to-noise argument. It may improve coarse-mode volume, effective radius, or fine/coarse mixture in some smoke-dust or marine layers while being honestly marked redundant or unsafe elsewhere. Direct $\alpha 1064$ also supports the 1064-nm lidar ratio and longwave extinction Angstrom curvature, with stronger downstream claims limited by the available independent validation.

## Method
### M0_background
*Build the fixed instrument, physics, and y0 inversion that every comparison shares.*

1. Build one calibration table indexed by the lidar's own range bin, signal count level, and calibration-state ID. Correct raw molecular and combined counts for background, detector dead time, laser energy, overlap, and gain; from repeated matched clear-air profiles, estimate one positive-semidefinite joint covariance matrix and store its baseline, cross-channel, and $\alpha 1064$ blocks together with sample count, conditioning, and quality flags. Keep each quality-controlled calibration state separate for later stress testing.
   - _Why:_ $\alpha 1064$ shares noise and calibration effects with y0, so those shared parts must be removed before the channel can be called independent.
2. Use one shared particle record containing fine- and coarse-mode volume, median radius, width, complex refractive index, and shape family. Write adapters that send this same record to miepython, GRASP, and T-matrix, fold their optical coefficients through the measured channel response, and return predictions in the same units and order as y0 and $\alpha 1064$. Freeze one adapter as the deployed nominal model and list every retained calibration-state/physics-model combination as an outer model with a permanent ID.
   - _Why:_ The outer set represents plausible particle and calibration mismatch that the deployed nominal inversion may not contain.
3. Expose the existing y0 inversion through one interface that accepts y0, R00, the nominal forward model, prior, and vertical-coupling configuration. It must return state samples, normalized weights, its normal convergence diagnostics, and every requested product $q_{z}$ for each sample. Run every laboratory-used choice for the anchor's acceptance window, accepted-solution count, and tie rule as a separately labeled arm; do not score a channel when the baseline arm itself fails its standard posterior-quality check.
   - _Why:_ An unchanged baseline ensures that any arm difference comes from revealing $\alpha 1064$ rather than from a new regularizer or model architecture.

### M1_conditional_channel
*Extract the part of $\alpha 1064$ that is genuinely new after conditioning on y0.*

4. For every baseline sample and outer model, predict y0 and $\alpha 1064$, solve the baseline covariance system for the y0 residual, and use the result to form the conditional $\alpha 1064 mean$. Obtain the genuinely new $\alpha 1064$ noise from the Schur complement using stable matrix solves, not a direct inverse; symmetrize and check that the result is positive semidefinite. Store a tensor indexed by model, posterior sample, altitude/product, and channel together with an invalid-covariance flag.

*Conditional alpha1064 prediction after accounting for the baseline-channel residual carried by correlated noise.*
$$ \mu_{s\mid 0}^{(m)}(x)=F_s^{(m)}(x)+R_{s0}R_{00}^{-1}\left(y_0-F_0^{(m)}(x)\right) \tag{1} $$


*Schur-complement variance of the genuinely new random information in alpha1064.*
$$ S_{s\mid 0}=R_{ss}-R_{s0}R_{00}^{-1}R_{0s} \tag{2} $$

   - _Why:_ This prevents the same correlated observation information from being counted once in y0 and again in $\alpha 1064$.

### M2_robust_release
*Estimate worst-model product risk, compare occupied utility baselines, and release only certified products.*

5. Within each outer model, sample a y0-compatible truth state and conditional $\alpha 1064$ noise, generate a hypothetical $\alpha 1064$ measurement, and pass it through the unchanged nominal update. For every draw, store truth q, baseline estimate a0, updated estimate a1, both squared losses, model ID, product ID, and altitude. Average the paired loss improvement for each model, report paired-bootstrap uncertainty, and define $`DeltaR_{1064}`$ as the smallest model-specific point estimate; its sign is the release decision.

*Paired product-risk improvement under one independently declared calibration and scattering model.*
$$ \Delta R_m(q,z)=\mathbb{E}_m\!\left[(q-a_0(y_0))^2-(q-a_1(y_0,s_m))^2\mid y_0\right] \tag{3} $$


*Worst-declared-model channel-value certificate used for product release.*
$$ \Delta R_{1064}(q,z)=\min_{m\in\mathcal{M}}\Delta R_m(q,z) \tag{4} $$

   - _Why:_ A positive minimum means the channel helps the declared product under every calibration and scattering model being defended.
6. From the same samples, calculate ordinary goal-oriented posterior-variance reduction and the local covariance variance-minus-bias approximation. Store them next to $`DeltaR_{1064}`$ under the same product and altitude keys, but mark both as diagnostic-only fields and make the release function accept only $`DeltaR_{1064}`$.
   - _Why:_ These established scores show whether the robust risk certificate adds information beyond ordinary GO-OED or a local sensitivity proxy.
7. Only after the certificate is fixed, evaluate the measured $\alpha 1064$ likelihood for every baseline sample. For each product and altitude with positive $`DeltaR_{1064}`$, normalize the updated weights and form that product's augmented marginal distribution; otherwise copy its baseline distribution. Keep separate weights for each product, because one $\alpha 1064$ measurement may be certified for coarse volume but not refractive index, and label every output with the decision and worst outer model.

*Product-specific release rule: update only when robust channel value is positive.*
$$ p_{\mathrm{out}}(q)=\mathbb{1}[\Delta R_{1064}>0]p(q\mid y_0,s)+\mathbb{1}[\Delta R_{1064}\leq0]p(q\mid y_0) \tag{5} $$

   - _Why:_ The method converts the diagnostic into a product-specific release rule without forcing a weak or biased channel into every result.

### M3_validation
*Falsify the risk certificate on synthetic truth, independent field products, and optional spectral depolarization.*

8. Create synthetic truth from every declared OPAC/AERONET particle state and outer model, convert it into the instrument's correlated observations, and hide the generating model from the nominal inversion. Run y0-only, unconditional $\alpha 1064$, ordinary goal-oriented gating, and RCCV-HSRL on the same y0 cases. Save estimate, interval, squared error, proper score, coverage, certificate, baseline utility scores, product, altitude, and outer model in one paired evaluation table before any averaging.
   - _Why:_ Known truth separates real error and coverage from a posterior that merely becomes narrower.
9. First convert the lidar result to the quantity measured by the reference: integrate over an isolated layer or the full column for AERONET Version 3 Level 2, and compare native height bins only with a vertically resolved in-situ profile. 【author decision: predeclare the allowed time difference, horizontal or air-mass match, isolated-layer rule, and vertical reference instrument using the site's geometry and measurement cadence.】 Join records with that rule, keep unmatched cases visible, and save paired error, coverage, aerosol class, altitude, $\alpha 1064$ signal-to-noise ratio, and certificate sign.
   - _Why:_ This preserves the same estimand between lidar and reference data and tests whether the controlled result transfers to field observations.
10. When $\delta 355$ and $\delta 1064$ are available, add them to y0, re-estimate the larger baseline and cross-channel covariance from co-registered calibration data, and make every forward-model adapter output the two extra depolarization ratios. Repeat the same inversion, conditional channel, risk, release, and validation pipeline without changing the outer model set or decision rule. Store matched $1\delta $ and $3\delta $ certificates for each product and altitude.
   - _Why:_ This directly tests whether spectral depolarization already removes the ambiguity that $\alpha 1064$ was intended to resolve.

