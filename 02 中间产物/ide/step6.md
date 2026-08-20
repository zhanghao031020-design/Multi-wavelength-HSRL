# Step 6: Compare against proposed novelty

Timestamp: 2026-08-17T16:19:34+08:00

- **Proposed work**
  - Title: ROF-HSRL
  - Date: —
  - Source: —
  - Problem framing: Minimum resolution at which independent alpha1064 increases calibrated product reportability.
  - Core mechanism: Multiresolution raw-channel likelihood plus model-robust product profile likelihood and abstention.
  - Key insight: Hardware value is selective report-rate gain at fixed coverage/risk and resolution cost.
  - Application domain: Nonspherical coarse-mode effective-radius profiles.

- **McLean et al. (2021)**
  - Title: Retrieval of aerosol microphysical properties from atmospheric lidar sounding
  - Date: 2021-07
  - Source: https://doi.org/10.5194/amt-14-4755-2021
  - Problem framing: Compare microphysical retrieval with and without alpha1064 under fixed noise.
  - Core mechanism: Prior-constrained bimodal point inversion and aggregate retrieval metrics.
  - Key insight: Noise can remove alpha1064's idealized effective-radius benefit.
  - Application domain: Fine/coarse aerosol microphysics.
  - Axes matching: 3/4; **Level 2 — High Overlap (one axis differs).**

- **Burton et al. (2016)**
  - Title: Information content and sensitivity of the 3beta+2alpha lidar measurement system
  - Date: 2016-11
  - Source: https://doi.org/10.5194/amt-9-5555-2016
  - Problem framing: Separate measurement information from inversion assumptions.
  - Core mechanism: OE/Jacobian degrees of freedom and covariance propagation.
  - Key insight: Full aerosol microphysics is underdetermined by the optical vector.
  - Application domain: Multiwavelength lidar microphysics.
  - Axes matching: 3/4; **Level 2 — High Overlap (one axis differs).**

- **Böckmann, Ritter & Graßl (2024)**
  - Title: Improvement of Aerosol Coarse-Mode Detection through Additional Use of Infrared Wavelengths
  - Date: 2024-04
  - Source: https://doi.org/10.3390/rs16091576
  - Problem framing: Attribute coarse-mode improvement to added longwave channels.
  - Core mechanism: Regularized inversion with extra 910/1500 nm backscatter.
  - Key insight: Longwave optical response helps recover coarse modes.
  - Application domain: Coarse aerosol effective radius/size distribution.
  - Axes matching: 3/4; **Level 2 — High Overlap (one axis differs).**

- **AecroFormer (2025)**
  - Title: First Noise-Robust Aerosol Microphysical Retrieval With Transformer Framework
  - Date: 2025
  - Source: https://doi.org/10.1109/TGRS.2025.3594223
  - Problem framing: Compare 3beta+3alpha and 3beta+2alpha microphysical retrieval under noise.
  - Core mechanism: Synthetic-trained attention/MLP point estimator.
  - Key insight: Extinction channels constrain microphysics, while 3beta+2alpha can be minimally viable.
  - Application domain: Aerosol effective radius and refractive index.
  - Axes matching: 3/4; **Level 2 — High Overlap (one axis differs).**

- **TiARA v2.1 (2026)**
  - Title: TiARA (Version 2.1)
  - Date: 2026-02
  - Source: https://doi.org/10.3390/rs18040658
  - Problem framing: Stable product retrieval for noisy aerosol mixtures.
  - Core mechanism: Tikhonov solution ensembles, GCM stabilization, and QA rules.
  - Key insight: Separate mode products remain underdetermined even when totals look stable.
  - Application domain: Mixed-aerosol microphysics.
  - Axes matching: 2/4; **Level 3 — Medium Overlap (two axes differ).**

- **ATLAS2.0 Part 1 (2026)**
  - Title: Model of Randomly Oriented Spheroids, Part 1
  - Date: 2026-05
  - Source: https://doi.org/10.3390/rs18101595
  - Problem framing: Information boundary for nonspherical aerosol microphysics.
  - Core mechanism: 3beta+2alpha+3delta spheroid lookup-table analysis.
  - Key insight: Spectral depolarization adds size/mode information.
  - Application domain: Nonspherical aerosol microphysics.
  - Axes matching: 2/4; **Level 3 — Medium Overlap (two axes differ).**

- **Chang et al. (2025)**
  - Title: Retrieval of microphysical properties of dust aerosols using various particle scattering models
  - Date: 2025
  - Source: https://doi.org/10.5194/acp-25-6787-2025
  - Problem framing: Test dust microphysical stability across shape and depolarization-channel choices.
  - Core mechanism: Regularized 3beta+2alpha+n-delta inversions with multiple scattering models.
  - Key insight: A depolarization channel can add ill-posedness under model/sensitivity mismatch.
  - Application domain: Dust effective radius and volume.
  - Axes matching: 2/4; **Level 3 — Medium Overlap (two axes differ).**
