import json
import re
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(r"C:\Users\HaoZhang\Documents\Codex\2026-08-17\ide")
WORK = ROOT / "work" / "scoop_check"
STAMP = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def norm(title: str) -> str:
    return re.sub(r"\s+", " ", title).strip().lower()


triage = json.loads((WORK / "triage.json").read_text(encoding="utf-8"))
papers = [paper for paper in triage["papers"] if paper.get("relevant")]

recalled = [
    {
        "title": "Retrieval of aerosol microphysical properties from atmospheric lidar sounding: an investigation using synthetic measurements and data from the ACEPOL campaign",
        "date": "2021-07-01",
        "url": "https://doi.org/10.5194/amt-14-4755-2021",
        "four_axis_summary": {
            "problem_framing": "Compare aerosol microphysical retrievals from a 3alpha+3beta+3delta super-lidar with a 2alpha+3beta+3delta HSRL-2 configuration, under noise and on real ACEPOL data.",
            "core_mechanism": "Fit a prior-constrained bimodal fine/coarse aerosol state to synthetic and airborne lidar optical vectors and compare point-estimate errors.",
            "key_insight": "Adding alpha1064 helps effective radius in noise-free simulations, but realistic measurement noise removes most of that extra constraint.",
            "application_domain": "Vertically resolved aerosol microphysical retrieval, including coarse-mode effective radius.",
        },
        "overlap_score": 3,
        "source": "model-recall, verified full text; DOI 10.5194/amt-14-4755-2021",
    },
    {
        "title": "Information content and sensitivity of the 3beta+2alpha lidar measurement system for aerosol microphysical retrievals",
        "date": "2016-11-22",
        "url": "https://doi.org/10.5194/amt-9-5555-2016",
        "four_axis_summary": {
            "problem_framing": "Determine which microphysical quantities a 3beta+2alpha lidar observation constrains independently of a chosen inversion algorithm.",
            "core_mechanism": "Use an error-normalized Jacobian, optimal-estimation information content, propagated covariance, and parameter cross-talk on a Mie lookup table.",
            "key_insight": "The full microphysical state is underdetermined; improved inversion cannot replace missing measurement information.",
            "application_domain": "Multiwavelength HSRL/Raman aerosol microphysical retrieval.",
        },
        "overlap_score": 3,
        "source": "model-recall, verified full text; DOI 10.5194/amt-9-5555-2016",
    },
    {
        "title": "Improvement of Aerosol Coarse-Mode Detection through Additional Use of Infrared Wavelengths in the Inversion of Arctic Lidar Data",
        "date": "2024-04-29",
        "url": "https://doi.org/10.3390/rs16091576",
        "four_axis_summary": {
            "problem_framing": "Test whether additional 910 and 1500 nm backscatter observations improve coarse-mode and effective-radius recovery.",
            "core_mechanism": "Regularized inversion of synthetic Arctic aerosol optical vectors with and without added infrared backscatter wavelengths.",
            "key_insight": "Long wavelengths carry size sensitivity that can recover weak coarse modes missed by the standard 355/532/1064 configuration.",
            "application_domain": "Coarse-mode aerosol size retrieval from multiwavelength lidar.",
        },
        "overlap_score": 3,
        "source": "model-recall, verified full text; DOI 10.3390/rs16091576",
    },
    {
        "title": "TiARA (Version 2.1): Simulations of Particle Microphysical Parameters Retrievals Based on MERRA-2 Synthetic Organic Carbon-Dust Mixtures in the Context of Multiwavelength Lidar Data",
        "date": "2026-02-21",
        "url": "https://doi.org/10.3390/rs18040658",
        "four_axis_summary": {
            "problem_framing": "Retrieve effective radius and concentration products for noisy organic-carbon/dust mixtures from 3beta+2alpha lidar vectors.",
            "core_mechanism": "Automated Tikhonov inversion, solution-space averaging, gradient-correlation stabilization, and quality rules.",
            "key_insight": "Total-mixture products can be stable while separate fine/coarse-mode quantities remain strongly underdetermined.",
            "application_domain": "Automated aerosol microphysical retrieval for mixed spherical/nonspherical aerosol.",
        },
        "overlap_score": 2,
        "source": "model-recall, verified full text; DOI 10.3390/rs18040658",
    },
    {
        "title": "Model of Randomly Oriented Spheroids for the Retrieval of Non-Spherical Particle Microphysical Parameters from 3beta+2alpha+3delta Lidar Measurements, Part 1: Structure and Analysis of the Information Content of a Central Spheroid Look-Up Table",
        "date": "2026-05",
        "url": "https://doi.org/10.3390/rs18101595",
        "four_axis_summary": {
            "problem_framing": "Characterize information content and determinacy for nonspherical-particle microphysics from 3beta+2alpha+3delta observations.",
            "core_mechanism": "Analyze a 64,032-entry spheroid optical/microphysical lookup table and its spectral depolarization structure.",
            "key_insight": "Spectral depolarization adds particle-size and mode information, but model and measurement errors bound what can be extracted.",
            "application_domain": "Nonspherical aerosol size, shape, and refractive-index retrieval.",
        },
        "overlap_score": 2,
        "source": "model-recall, verified full text; DOI 10.3390/rs18101595",
    },
]

seen = {norm(paper["title"]) for paper in papers}
for paper in recalled:
    if norm(paper["title"]) not in seen:
        papers.append(paper)
        seen.add(norm(paper["title"]))


def paper_block(paper: dict) -> str:
    axes = paper.get("four_axis_summary", {})
    source = paper.get("source") or paper.get("url") or paper.get("doi") or "unknown"
    return "\n".join(
        [
            f"- **Title:** {paper.get('title', '—')}",
            f"  - Date: {paper.get('date') or 'unknown'}",
            f"  - Problem framing: {axes.get('problem_framing', 'Not stated in available metadata.')}",
            f"  - Core mechanism: {axes.get('core_mechanism', 'Not stated in available metadata.')}",
            f"  - Key insight: {axes.get('key_insight', 'Not stated in available metadata.')}",
            f"  - Application domain: {axes.get('application_domain', 'Not stated in available metadata.')}",
            f"  - Overlap score: {paper.get('overlap_score', 0)}/4",
            f"  - Source: {source}",
        ]
    )


structured = "\n\n".join(paper_block(paper) for paper in papers)

claim = """- **Problem framing:** Determine the minimum time/height aggregation at which independently measured alpha1064 increases the calibrated reportable fraction of nonspherical coarse-mode effective radius, against deletion and equal-photon shortwave controls.
- **Core mechanism:** Joint raw-channel/full-covariance likelihood, target-independent layer segmentation, multiresolution aggregation, nuisance-profiled confidence sets across scattering-model families, and per-product abstention.
- **Key insight:** A weak channel's hardware value is a resolution-risk-coverage frontier, not the average RMSE reduction from adding one idealized input dimension.
- **Application domain:** Optical-equivalent coarse-mode effective-radius profiling in nonspherical dust/ash layers."""

queries = """1. `three wavelength HSRL aerosol microphysical retrieval 355 532 1064 extinction backscatter depolarization`
2. `multiwavelength lidar aerosol microphysics inversion`
3. Initial method-signature query `product specific profile likelihood lidar channel information content` was mostly lexical noise; it was replaced by `1064 nm extinction aerosol lidar effective radius information content`.

API coverage: arXiv and Crossref returned results; Semantic Scholar returned results for two searches and 429 for others; OpenAlex returned 429; DBLP/OpenReview returned zero relevant records. The search-based pool was title/DOI/arXiv deduplicated, semantically filtered to 11 relevant papers, then augmented with five verified, nonduplicate anchors from model recall."""

deep_dive = """1. **McLean et al. (2021), AMT 14, 4755–4771.** Full text verified. It directly compares 3alpha+3beta+3delta against deletion of alpha1064. Section 3.1 assumes 5% backscatter/AOD errors; Sect. 4 and the conclusion state that alpha1064 reduces effective-radius error without noise, while measurement noise diminishes the extra constraint. Scope: bimodal prior-constrained synthetic retrieval plus one real HSRL-2 smoke case; no product-specific confidence coverage or adaptive resolution.
2. **Burton et al. (2016), AMT 9, 5555–5574.** Full text verified. The abstract and Sect. 3 use a retrieval-independent Jacobian/OE analysis for 3beta+2alpha and conclude that the state is underdetermined. Its covariance assumes benchmark channel errors and no inter-channel correlation; it does not examine direct alpha1064 or selective report rate.
3. **Böckmann, Ritter & Graßl (2024), Remote Sensing 16, 1576.** Full text verified. The abstract and Sects. 2–4 add 910/1500 nm backscatter to regularized inversion and show improved coarse-mode representation. It validates longwave size sensitivity but not alpha1064 extinction or an equal-photon control.
4. **AecroFormer (2025), IEEE TGRS.** Abstract-level fallback: publisher full text was unavailable. It trains on 1.1 million spherical Mie samples and explicitly compares 3beta+3alpha with 3beta+2alpha under 10% Gaussian noise, reporting point errors and identifying 3beta+2alpha as minimally viable. It lacks nonspherical model envelopes and abstention coverage.
5. **TiARA v2.1 (2026), Remote Sensing 18, 658.** Full text verified. Sect. 4 averages selected regularized solutions and applies GCM quality logic; Sect. 5 calls separate fine/coarse quantities highly underdetermined. It provides QA but not alpha1064 attribution or per-product frequentist coverage.
6. **ATLAS2.0 Part 1 (2026), Remote Sensing 18, 1595.** Full text verified. It studies a 3beta+2alpha+3delta spheroid LUT and reports eight independent measured pieces of information. Its information source is the three-wavelength depolarization spectrum, unavailable in the proposed hardware.
7. **Chang et al. (2025), ACP 25, 6787–6813.** Full text verified. It compares irregular-hexahedron, spheroid and sphere inversions with 3beta+2alpha+n-delta. Sect. 5 shows that delta532 can increase ill-posedness for some large-particle/model cases, motivating model-robust gating rather than assuming every channel helps."""

comparison = """- **Proposed work**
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
  - Axes matching: 2/4; **Level 3 — Medium Overlap (two axes differ).**"""

delta = "Unlike McLean et al. (2021), which compares fixed-noise 3alpha+3beta+3delta and 2alpha+3beta+3delta point retrievals and finds that noise removes most alpha1064 effective-radius gains, ROF-HSRL estimates the minimum time/height aggregation at which independently measured alpha1064 makes one coarse-mode product reportable with calibrated coverage, versus deletion and equal-photon shortwave controls, yielding a hardware-design resolution–reportability frontier."

full_report = f"""# Verdict

**Level 2 — High Overlap**

The broad retrieval and channel-value claims are already occupied by McLean et al. (2021), Burton et al. (2016), Böckmann et al. (2024), and AecroFormer (2025). The narrow claim survives only on its product-profiled, coverage-calibrated, multiresolution selective-risk mechanism.

# Delta

> {delta}

# Decomposed claim

{claim}

# Structured papers

{structured}

# Comparison result

{comparison}
"""

(WORK / "full_scoop_report.md").write_text(full_report, encoding="utf-8")

steps = {
    1: ("Decompose the novelty", claim),
    2: ("Search and deduplicate", queries),
    3: ("Abstract-level triage", structured),
    4: ("Identify high-potential candidates", "Seven candidates selected for mechanism or channel-comparison overlap:\n\n" + "\n".join(f"{i}. {name}" for i, name in enumerate(["McLean et al. (2021)", "Burton et al. (2016)", "Böckmann, Ritter & Graßl (2024)", "AecroFormer (2025)", "TiARA v2.1 (2026)", "ATLAS2.0 Part 1 (2026)", "Chang et al. (2025)"], 1))),
    5: ("Full-paper deep dive", deep_dive),
    6: ("Compare against proposed novelty", comparison),
    7: ("Articulate the delta", f"**Verdict:** Level 2 — High Overlap\n\n> {delta}"),
}
for number, (name, content) in steps.items():
    body = f"# Step {number}: {name}\n\nTimestamp: {STAMP}\n\n{content}\n"
    (ROOT / f"step{number}.md").write_text(body, encoding="utf-8")

print(f"wrote {WORK / 'full_scoop_report.md'}")
print(f"structured papers: {len(papers)}")
