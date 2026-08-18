# Step 3: Abstract-level triage

Timestamp: 2026-08-17T16:19:34+08:00

- **Title:** Retrieval of Intensive Aerosol Microphysical Parameters from  Multiwavelength Raman/HSRL Lidar: Feasibility Study with  Artificial Neural Networks
  - Date: unknown
  - Problem framing: Estimate effective radius and complex refractive index from alternative 355/532/1064 nm backscatter-extinction channel combinations, including 3beta+2alpha and reduced-input cases.
  - Core mechanism: Train feedforward multilayer-perceptron networks on synthetic Mie calculations for monomodal particle-size distributions.
  - Key insight: Channel combinations encode different amounts of microphysical information, and lidar ratios plus extinction Angstrom exponents correlate with effective radius.
  - Application domain: Atmospheric aerosol microphysical retrieval under spherical Mie, monomodal synthetic assumptions; the tested radius range extends into coarse sizes.
  - Overlap score: 3/4
  - Source: https://doi.org/10.5194/amt-2016-7

- **Title:** Using Combined 532 NM HSRL and 1064 NM Elastic-Scatter Lidar Observations to Verify and Update CRAM Dual-Wavelength Aerosol Retrieval Models
  - Date: 2008
  - Problem framing: Verify and update dual-wavelength aerosol retrieval models using combined 532 nm HSRL and 1064 nm elastic-scatter observations.
  - Core mechanism: The available metadata names a combined-channel observational update; no abstract supplies algorithmic details.
  - Key insight: Not stated in the available metadata.
  - Application domain: Atmospheric aerosol retrieval from 532/1064 nm lidar observations.
  - Overlap score: 1/4
  - Source: https://doi.org/10.1109/igarss.2008.4779055

- **Title:** THE ADVANTAGES OF AN ADDITIONAL RAMAN CHANNEL IN MULTI-WAVELENGTH LIDAR WITHIN 355-1064 NM FOR RETRIEVAL OF THE AEROSOL MICROPHYSICAL CHARACTERISTICS
  - Date: 2023-08-25
  - Problem framing: Test the benefit of an additional infrared Raman channel for jointly retrieving refractive index and bimodal particle-size distributions over 355-1064 nm.
  - Core mechanism: Invert synthetic lidar data for separate fine/coarse refractive indices and size distributions across 462 empirical bimodal models.
  - Key insight: An infrared Raman channel may add microphysical constraint beyond conventional multiwavelength lidar inputs.
  - Application domain: Weakly absorbing spherical aerosol mixtures with distinct fine and coarse modes.
  - Overlap score: 3/4
  - Source: https://doi.org/10.15372/aoo20230803

- **Title:** Pre-filter analysis for retrieval of microphysical particle parameters: a quality-assurance method applied to 3 backscatter (β) +2 extinction (α) optical data taken with HSRL/Raman lidar
  - Date: 2023-07-01
  - Problem framing: Characterize and quality-assure the solution space linking 3beta+2alpha lidar optical data to effective radius, refractive index, and size distributions.
  - Core mechanism: Generate synthetic monomodal and bimodal optical data, derive intensive-parameter criteria, and test smoothness, closeness, convergence, and stability before inversion.
  - Key insight: Explicit solution-space diagnostics can reject optical inputs that do not support stable microphysical retrievals.
  - Application domain: Fine and coarse atmospheric aerosols, including irregular particle shapes and wavelength/size-dependent refractive index; demonstrated on an ORACLES HSRL-2 case.
  - Overlap score: 3/4
  - Source: https://doi.org/10.1364/ao.483151

- **Title:** Implementation of Rotational Raman Channel in Multiwavelength Aerosol Lidar to Improve Measurements of Particle Extinction and Backscattering at 532 NM
  - Date: 2016-06-01
  - Problem framing: Add a 532 nm rotational Raman channel to an existing multiwavelength lidar to improve aerosol extinction and backscatter measurement.
  - Core mechanism: Select a low-temperature-sensitivity anti-Stokes rotational Raman band with a 2.3 nm interference filter and demonstrate alpha_532 observations.
  - Key insight: The selected rotational Raman spectral range limits cross-section temperature dependence to about one percent.
  - Application domain: Ground-based multiwavelength atmospheric aerosol lidar and subsequent particle-microphysics inversion.
  - Overlap score: 2/4
  - Source: https://www.semanticscholar.org/paper/d3328dd464045c44e8f3b0f3b5d3609e567a137c

- **Title:** Retrievals of aerosol microphysics from simulations of spaceborne multiwavelength lidar measurements
  - Date: 2018
  - Problem framing: Retrieve aerosol microphysics from simulated spaceborne multiwavelength lidar measurements, as indicated by the title.
  - Core mechanism: Not stated in the available metadata.
  - Key insight: Not stated in the available metadata.
  - Application domain: Spaceborne multiwavelength atmospheric aerosol lidar.
  - Overlap score: 2/4
  - Source: https://www.semanticscholar.org/paper/6ec8c4ffd96cefbbd0665b4500eced5b6c063258

- **Title:** Aerosol Typing from Linear estimations for the Analytical Separation (ATLAS) of complex aerosol mixtures and improved identification of microphysical parameters from multiwavelength lidar data, part 2: case studies.
  - Date: 2024-12-12
  - Problem framing: Improve microphysical retrieval from underdetermined multiwavelength lidar observations of complex aerosol mixtures by using aerosol-type information.
  - Core mechanism: Separate mixture optical data into component aerosol types with ATLAS, then invert each component using TiARA Tikhonov regularization.
  - Key insight: Typing and component separation constrain an otherwise ill-posed inversion and enable more detailed microphysical estimates.
  - Application domain: Observed multi-component layers containing fine urban/smoke and coarse dust, marine, and pollen aerosol.
  - Overlap score: 2/4
  - Source: https://www.semanticscholar.org/paper/5e1fd8eec7462d69ab603e69d2d06b66843ffe07

- **Title:** Simulations of spaceborne multiwavelength lidar measurements and retrievals of aerosol microphysics
  - Date: 2016-06-07
  - Problem framing: Quantify inversion yield and retrieval performance for simulated spaceborne multiwavelength lidar, including reduced optical-data cases and coarse-mode sensitivity.
  - Core mechanism: Drive a satellite-orbit lidar simulator with a global atmospheric model and compare inverted microphysics with model truth.
  - Key insight: Reduced inputs may increase retrieval yield, but coarse-mode cases remain poorly constrained and may require ancillary or joint polarimeter data.
  - Application domain: Spaceborne atmospheric aerosol microphysics, explicitly contrasting fine- and coarse-mode cases.
  - Overlap score: 3/4
  - Source: https://www.semanticscholar.org/paper/083dda46b19b685bc13879417b8e56254a01816d

- **Title:** AecroFormer: First Noise-Robust Aerosol Microphysical Retrieval With Transformer Framework for Multiwavelength Raman Lidar Data
  - Date: 2025
  - Problem framing: Retrieve effective radius and refractive index robustly under noise from 355/532/1064 nm multiwavelength Raman-lidar channel combinations, including 3beta+3alpha and 3beta+2alpha.
  - Core mechanism: Train an attention-augmented MLP on 1.1 million synthetic Mie samples and compare channel configurations under Gaussian noise.
  - Key insight: Extinction channels are important for microphysical constraint, while 3beta+2alpha is presented as a minimal viable setup.
  - Application domain: Atmospheric aerosol retrieval for spherical monomodal particle-size distributions, with limited real-case validation.
  - Overlap score: 3/4
  - Source: https://www.semanticscholar.org/paper/3611a2822c18e742e0523b019a5f98b39579d210

- **Title:** Hybrid regularization method for the ill-posed inversion of multiwavelength lidar data in the retrieval of aerosol size distributions
  - Date: 2001-03-20
  - Problem framing: Recover aerosol size distributions from ill-posed multiwavelength lidar inversions.
  - Core mechanism: Apply a hybrid regularization method; further details are not present in the available metadata.
  - Key insight: Not stated in the available metadata.
  - Application domain: Atmospheric aerosol size-distribution retrieval from multiwavelength lidar.
  - Overlap score: 2/4
  - Source: https://doi.org/10.1364/ao.40.001329

- **Title:** Inversion of multiwavelength Raman lidar data for retrieval of bimodal aerosol size distribution
  - Date: 2004-02-10
  - Problem framing: Retrieve a bimodal aerosol size distribution from multiwavelength Raman-lidar data.
  - Core mechanism: Perform an inversion of multiwavelength Raman optical inputs; algorithmic details are not present in the available metadata.
  - Key insight: Not stated in the available metadata.
  - Application domain: Atmospheric aerosol with a bimodal size distribution, encompassing size-distribution retrieval relevant to coarse-mode separation.
  - Overlap score: 2/4
  - Source: https://doi.org/10.1364/ao.43.001180

- **Title:** Retrieval of aerosol microphysical properties from atmospheric lidar sounding: an investigation using synthetic measurements and data from the ACEPOL campaign
  - Date: 2021-07-01
  - Problem framing: Compare aerosol microphysical retrievals from a 3alpha+3beta+3delta super-lidar with a 2alpha+3beta+3delta HSRL-2 configuration, under noise and on real ACEPOL data.
  - Core mechanism: Fit a prior-constrained bimodal fine/coarse aerosol state to synthetic and airborne lidar optical vectors and compare point-estimate errors.
  - Key insight: Adding alpha1064 helps effective radius in noise-free simulations, but realistic measurement noise removes most of that extra constraint.
  - Application domain: Vertically resolved aerosol microphysical retrieval, including coarse-mode effective radius.
  - Overlap score: 3/4
  - Source: model-recall, verified full text; DOI 10.5194/amt-14-4755-2021

- **Title:** Information content and sensitivity of the 3beta+2alpha lidar measurement system for aerosol microphysical retrievals
  - Date: 2016-11-22
  - Problem framing: Determine which microphysical quantities a 3beta+2alpha lidar observation constrains independently of a chosen inversion algorithm.
  - Core mechanism: Use an error-normalized Jacobian, optimal-estimation information content, propagated covariance, and parameter cross-talk on a Mie lookup table.
  - Key insight: The full microphysical state is underdetermined; improved inversion cannot replace missing measurement information.
  - Application domain: Multiwavelength HSRL/Raman aerosol microphysical retrieval.
  - Overlap score: 3/4
  - Source: model-recall, verified full text; DOI 10.5194/amt-9-5555-2016

- **Title:** Improvement of Aerosol Coarse-Mode Detection through Additional Use of Infrared Wavelengths in the Inversion of Arctic Lidar Data
  - Date: 2024-04-29
  - Problem framing: Test whether additional 910 and 1500 nm backscatter observations improve coarse-mode and effective-radius recovery.
  - Core mechanism: Regularized inversion of synthetic Arctic aerosol optical vectors with and without added infrared backscatter wavelengths.
  - Key insight: Long wavelengths carry size sensitivity that can recover weak coarse modes missed by the standard 355/532/1064 configuration.
  - Application domain: Coarse-mode aerosol size retrieval from multiwavelength lidar.
  - Overlap score: 3/4
  - Source: model-recall, verified full text; DOI 10.3390/rs16091576

- **Title:** TiARA (Version 2.1): Simulations of Particle Microphysical Parameters Retrievals Based on MERRA-2 Synthetic Organic Carbon-Dust Mixtures in the Context of Multiwavelength Lidar Data
  - Date: 2026-02-21
  - Problem framing: Retrieve effective radius and concentration products for noisy organic-carbon/dust mixtures from 3beta+2alpha lidar vectors.
  - Core mechanism: Automated Tikhonov inversion, solution-space averaging, gradient-correlation stabilization, and quality rules.
  - Key insight: Total-mixture products can be stable while separate fine/coarse-mode quantities remain strongly underdetermined.
  - Application domain: Automated aerosol microphysical retrieval for mixed spherical/nonspherical aerosol.
  - Overlap score: 2/4
  - Source: model-recall, verified full text; DOI 10.3390/rs18040658

- **Title:** Model of Randomly Oriented Spheroids for the Retrieval of Non-Spherical Particle Microphysical Parameters from 3beta+2alpha+3delta Lidar Measurements, Part 1: Structure and Analysis of the Information Content of a Central Spheroid Look-Up Table
  - Date: 2026-05
  - Problem framing: Characterize information content and determinacy for nonspherical-particle microphysics from 3beta+2alpha+3delta observations.
  - Core mechanism: Analyze a 64,032-entry spheroid optical/microphysical lookup table and its spectral depolarization structure.
  - Key insight: Spectral depolarization adds particle-size and mode information, but model and measurement errors bound what can be extracted.
  - Application domain: Nonspherical aerosol size, shape, and refractive-index retrieval.
  - Overlap score: 2/4
  - Source: model-recall, verified full text; DOI 10.3390/rs18101595
