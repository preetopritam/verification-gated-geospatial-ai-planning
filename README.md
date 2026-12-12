<div align="center">

# Verification-Gated Geospatial AI for Robust Wireless Site Planning

### Multi-source Earth observation · standards-based propagation · machine learning · robust optimization · exact model verification

**Independent research by Pritam Kumar Das · manuscript in preparation**

[![Tests](https://github.com/preetopritam/verification-gated-geospatial-ai-planning/actions/workflows/tests.yml/badge.svg)](https://github.com/preetopritam/verification-gated-geospatial-ai-planning/actions/workflows/tests.yml)
[![Python](https://img.shields.io/badge/Python-%E2%89%A53.12-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Research](https://img.shields.io/badge/research-independent-475569)](#research-depth)

</div>

---

## Research question

**Can a learned surrogate reduce a large geospatial planning search space without allowing surrogate error to determine the final engineering decision?**

This project develops a verification-gated spatial decision pipeline in which machine learning is used to **screen** candidate solutions, while final deployments remain subject to a frozen standards-based propagation reference and exact robust optimization.

The study combines multi-source Earth observation, terrain/infrastructure data, ITU-R P.1812-7 propagation, robust site planning, direct and physics-seeded surrogate learning, external geographic transfer, baselines, sensitivity analysis, and exact downstream verification.

---

## Figure 1 · Leakage-safe research architecture

<p align="center"><img src="figures/01_research_architecture.svg" alt="Verification-gated research architecture" width="900"></p>

The chronology matters:

1. models are developed and frozen in **Khulna**;
2. frozen surrogates screen **Sylhet / Chattogram** candidates;
3. candidate pools are frozen;
4. **only then** are exact target-city P.1812 matrices used for final verification.

> **The surrogate proposes where to search; it does not certify the engineering decision.**

---

## Figure 2 · Study geography and external transfer

<p align="center"><img src="figures/02_study_geography.svg" alt="Study geography across Bangladesh" width="820"></p>

- **Khulna** — model development, spatial validation, held-out candidate audit, and final refit
- **Sylhet** — primary external validation with the frozen model specification
- **Chattogram** — implementation-corrected external replication

Only city-level locations are shown publicly. Exact candidate locations and final deployment coordinates remain private while the manuscript is unpublished.

---

## Research depth at a glance

| Dimension | Implemented evidence |
|---|---|
| **Geographic design** | Khulna development → Sylhet external validation → Chattogram corrected external replication |
| **Earth observation** | ESA WorldCover 2020, Dynamic World 2020, Copernicus LCFM 2020 |
| **Terrain / planning data** | FABDEM, OpenStreetMap-derived layers, raster/vector geometry |
| **Propagation reference** | ITU-R P.1812-7 at 3.5 GHz |
| **ML formulations** | Direct path-loss prediction + FSPL-seeded residual learning |
| **Spatial validation** | spatial CV, held-out candidate audit, frozen external transfer |
| **Optimization** | source-specific maximum coverage + normalized robust max-min planning |
| **Screening budgets** | K = 512 / 256 / 128 |
| **Baselines** | FSPL-only screening + repeated random candidate pools |
| **Final verification** | frozen pools → exact P.1812 evaluation → exact robust MILP |
| **Sensitivity / audit** | objective weights, clutter height, receiver threshold, feature ablation, source-neutral candidate audit |
| **Reproducibility** | frozen configurations, hashes, restart-safe checkpoints, pool manifests, correction chronology |

---

## Figure 3 · External validation

<p align="center"><img src="figures/03_external_validation_dashboard.svg" alt="External validation dashboard" width="900"></p>

| Domain | Role | Full candidates | Verified pool | Reduction | Exact result |
|---|---|---:|---:|---:|---|
| **Sylhet** | Primary external validation | 1,565 | 512 | **67.3%** | reference 8-site deployment recovered |
| **Chattogram** | Implementation-corrected external replication | 1,028 | 256 | **75.1%** | reference 8-site deployment recovered |

External exact-evaluation scale:

- **Sylhet:** 1,565 × 2,911 × 3 = **13,667,145** P.1812 link evaluations
- **Chattogram:** 1,028 × 1,803 × 3 = **5,560,452** P.1812 link evaluations
- **External total:** **19,227,597** exact model evaluations

Candidate pools are frozen before exact target-city evaluation and exact robust optimization.

---

## Figure 4 · Prediction accuracy is not decision quality

<p align="center"><img src="figures/04_prediction_vs_planning.svg" alt="Prediction versus planning ranking inversion" width="900"></p>

At **K = 128**, the FSPL-residual surrogate has lower average external link-prediction error in both external domains, while the Direct surrogate produces the higher exact robust planning objective.

| Domain | Better mean external MAE | Better exact robust objective |
|---|---|---|
| **Sylhet** | FSPL-residual | **Direct** |
| **Chattogram** | FSPL-residual | **Direct** |

> **prediction accuracy ≠ site-identity recovery ≠ downstream planning quality**

The objective differences are small. This establishes a deterministic **ranking inversion**, not a claim of a large practical performance gap.

---

## Research depth

### 1. Multi-source geospatial representation

The uncertainty study uses three operational 2020 land-cover representations:

- **ESA WorldCover 2020**
- **Dynamic World 2020** annual mean class probabilities → argmax
- **Copernicus LCFM 2020**

The products are harmonized into a common RF representation rather than treating one source as ground truth. FABDEM terrain and OpenStreetMap-derived planning layers are integrated separately.

### 2. Frozen propagation reference

The experiments use **ITU-R P.1812-7** at 3.5 GHz under a fixed engineering configuration.

This is a **standards-based computational reference**, not measured RF ground truth. P.1812-8 is now the current in-force revision; the frozen P.1812-7 version is retained here for experiment reproducibility. See [`docs/limitations.md`](docs/limitations.md).

### 3. Robust spatial optimization

For deployment $S$:

$$
z(S)=\min_{s \in \mathcal{S}}\frac{C_s(S)}{C_s^\star}
$$

where $C_s(S)$ is weighted coverage under scenario $s$, $C_s^\star$ is the full-candidate optimum for scenario $s$, and $z(S)$ is the worst normalized scenario performance.

### 4. Direct and physics-seeded ML

**Direct ML** predicts P.1812 loss directly from distance, terrain morphology, and land-cover/path features.

**FSPL-seeded residual ML** learns the residual around free-space path loss:

$$
L_{\mathrm{P.1812}}=L_{\mathrm{FSPL}}+\Delta L
$$

Candidate IDs and absolute coordinates are not used as predictive features.

### 5. Leakage-safe external screening

The model specification is developed and audited in Khulna, then frozen. For Sylhet and Chattogram, target-city geospatial/path features are passed through the frozen surrogate to create candidate pools.

**Exact target-city P.1812 labels are not used for external candidate ranking.** Pools are frozen before exact verification.

### 6. Robustness and reviewer-oriented audits

Completed analyses in the private archive include objective-weight sensitivity, representative clutter-height sensitivity, receiver-threshold sensitivity, feature ablation, source-neutral candidate expansion, FSPL/random baselines, surrogate-anchor quality bounds, artifact hashes, and correction chronology.

For the longer technical summary, see [`docs/research_depth.md`](docs/research_depth.md).

---

## Chattogram correction status

Chattogram is **not** described as an untouched prospective validation.

A CRS/unit error was identified in surrogate feature engineering after initial analysis. The corrected workflow restored path geometry to projected metric coordinates, left the exact P.1812 target matrix unchanged, did not retune the frozen model/hyperparameters, and froze corrected screening pools before corrected exact verification.

The domain is therefore reported as an **implementation-corrected external replication**.

---

## Public executable demonstration

The manuscript-oriented ranking/solver implementation and exact study matrices remain private while the work is unpublished.

The repository nevertheless includes a deterministic synthetic demonstration of the public architecture:

**synthetic reference → surrogate → candidate screening → exact reduced-pool optimization → reference verification**

```bash
git clone https://github.com/preetopritam/verification-gated-geospatial-ai-planning.git
cd verification-gated-geospatial-ai-planning
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -e .[dev]
python -m vgsp.synthetic_demo
pytest -q
```

The test suite contains **6 tests** covering the synthetic verification path and geospatial QA utilities.

<details>
<summary><b>Show synthetic software-demonstration figure</b></summary>

<br>

![Synthetic software demonstration](figures/synthetic_demo.png)

This is **software evidence only** — not a research result and not real study geography.

</details>

---

## Reproducible public figures

```bash
pip install -e ".[figures]"
python scripts/build_figures.py
```

The public figure pipeline combines Matplotlib, GeoPandas, `svgwrite`, and Plotly; interactive HTML counterparts are under [`figures/interactive/`](figures/interactive/).

---

## Transferable spatial decision-support methods

| This project | Transferable analogue |
|---|---|
| alternative land-cover representations | alternative satellite / environmental representations |
| standards-based propagation model | process / numerical / environmental model |
| candidate sites | sensors, interventions, assets, sampling locations |
| robust site planning | uncertainty-aware spatial prioritization |
| surrogate screening | computational acceleration |
| exact model verification | high-fidelity validation before action |

The transferable capability is building **geospatial AI pipelines in which heterogeneous spatial data, predictive models, and optimization must produce defensible decisions under uncertainty**.

---

## Data, references, and limitations

- [`docs/references.md`](docs/references.md) — standards, datasets, DOIs, attribution
- [`docs/data_sources.md`](docs/data_sources.md) — exact study sources and frozen versions
- [`docs/limitations.md`](docs/limitations.md) — scientific scope and model-version limitations
- [`docs/data_and_code_availability.md`](docs/data_and_code_availability.md) — public/private release boundary

---

## Technical stack

`Python` · `NumPy` · `Pandas` · `GeoPandas` · `Rasterio` · `PyProj` · `SciPy / HiGHS` · `scikit-learn` · `Matplotlib` · `Plotly` · `svgwrite` · `Google Earth Engine` · `OpenStreetMap` · `ITU-R P.1812`

---

## Publication status

**Manuscript in preparation.**

The public repository intentionally withholds exact study matrices, exact candidate identities, fitted research models, full experimental notebooks, and the unpublished screening/solver implementation. Those materials remain in a private reproducibility archive pending manuscript release and applicable journal/data-license requirements.

---

## Researcher

**Pritam Kumar Das**

[GitHub](https://github.com/preetopritam) · [Google Scholar](https://scholar.google.com/citations?hl=en&user=nZ0Ys7EAAAAJ)
