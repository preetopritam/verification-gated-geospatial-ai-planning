<div align="center">

# Verification-Gated Geospatial AI for Robust Wireless Site Planning

### Multi-source Earth observation · physical modeling · machine learning · robust optimization · exact verification

**Independent research by Pritam Kumar Das · manuscript in preparation**

[![Tests](https://github.com/preetopritam/verification-gated-geospatial-ai-planning/actions/workflows/tests.yml/badge.svg)](https://github.com/preetopritam/verification-gated-geospatial-ai-planning/actions/workflows/tests.yml)
[![Python](https://img.shields.io/badge/Python-%E2%89%A53.12-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Research](https://img.shields.io/badge/research-independent-475569)](#research-depth)

</div>

---

## Research question

**Can a learned surrogate reduce a large geospatial planning search space without allowing surrogate error to determine the final engineering decision?**

This project develops a verification-gated spatial decision pipeline in which machine learning is used to **screen** candidate solutions, while final deployments remain subject to a high-fidelity physical propagation model and exact robust optimization.

The study integrates three independent land-cover representations, terrain and infrastructure data, ITU-R P.1812 propagation, robust site planning, two surrogate-learning formulations, external geographic transfer, baseline comparisons, sensitivity analyses, and exact downstream verification.

---

## Figure 1 · Verification-gated research architecture

![Verification-gated research architecture](figures/01_research_architecture.png)

The workflow is deliberately staged:

**Earth observation & GIS → exact physical reference → learned screening → exact decision verification**

> **The surrogate proposes where to search; it does not certify the engineering decision.**

The final authority is the exact P.1812 physical reference plus exact robust optimization.

---

## Figure 2 · Study geography and external transfer

![Study geography](figures/02_study_geography.svg)

The research uses a geographic-transfer design:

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
| **Physical reference** | ITU-R P.1812-7 at 3.5 GHz |
| **ML formulations** | Direct path-loss prediction + FSPL-seeded residual learning |
| **Spatial validation** | spatial CV, held-out candidate audit, frozen external transfer |
| **Optimization** | source-specific maximum coverage + normalized robust max-min planning |
| **Screening budgets** | K = 512 / 256 / 128 |
| **Baselines** | FSPL-only screening + repeated random candidate pools |
| **Final verification** | frozen pools → exact P.1812 → exact robust MILP |
| **Sensitivity / audit** | objective weights, clutter height, receiver threshold, feature ablation, source-neutral candidate audit |
| **Reproducibility** | frozen configurations, hashes, restart-safe checkpoints, pool manifests, correction chronology |

---

## Figure 3 · External validation

![External validation dashboard](figures/03_external_validation_dashboard.svg)

| Domain | Role | Full candidates | Verified pool | Reduction | Exact result |
|---|---|---:|---:|---:|---|
| **Sylhet** | Primary external validation | 1,565 | 512 | **67.3%** | reference 8-site deployment recovered |
| **Chattogram** | Implementation-corrected external replication | 1,028 | 256 | **75.1%** | reference 8-site deployment recovered |

The external physical-verification workload alone contains:

- **Sylhet:** 1,565 × 2,911 × 3 = **13,667,145** exact P.1812 link evaluations
- **Chattogram:** 1,028 × 1,803 × 3 = **5,560,452** exact P.1812 link evaluations
- **External total:** **19,227,597** exact physical link evaluations

These are not surrogate-only results. Candidate pools are frozen first and then evaluated using the exact physical matrices and exact robust optimization.

---

## Figure 4 · Prediction accuracy is not decision quality

![Prediction versus planning](figures/04_prediction_vs_planning.svg)

At the aggressive **K = 128** screen, the FSPL-residual surrogate has lower average external link-prediction error in both external domains, but the Direct surrogate produces the higher exact robust planning objective.

| Domain | Better mean external MAE | Better exact robust objective |
|---|---|---|
| **Sylhet** | FSPL-residual | **Direct** |
| **Chattogram** | FSPL-residual | **Direct** |

This produces the central decision-oriented observation:

> **prediction accuracy ≠ site-identity recovery ≠ downstream planning quality**

The objective differences are small; this establishes a deterministic **ranking inversion**, not a claim of a large practical performance separation.

---

## Research depth

### 1. Multi-source geospatial representation

The propagation uncertainty study uses three operational 2020 land-cover representations:

- **ESA WorldCover 2020**
- **Dynamic World 2020** annual mean class probabilities → argmax
- **Copernicus LCFM 2020**

The products are harmonized into a common RF representation rather than treating one source as ground truth. Terrain and planning-support data include FABDEM and OpenStreetMap-derived layers.

### 2. Physical propagation modeling

The frozen reference model is **ITU-R P.1812-7** at 3.5 GHz. Candidate-to-demand paths include terrain and representative clutter information, producing exact multi-source path-loss matrices used for downstream verification.

### 3. Robust spatial optimization

Each land-cover scenario has a source-specific maximum-coverage reference optimum. Robust planning maximizes the worst normalized performance across scenarios under a fixed site budget.

GitHub-rendered formulation:

$$
z(S)=\min_{s \in \mathcal{S}}\frac{C_s(S)}{C_s^\star}
$$

where:

- $C_s(S)$ = weighted coverage achieved by deployment $S$ under scenario $s$
- $C_s^\star$ = full-candidate optimum for scenario $s$
- $z(S)$ = worst normalized scenario performance

Plain-text equivalent: `z(S) = min_s [ C_s(S) / C_s* ]`.

### 4. Direct and physics-seeded ML

Two frozen surrogate formulations are evaluated.

**Direct ML**  
Predict P.1812 loss directly from distance, terrain morphology, and land-cover/path features.

**FSPL-seeded residual ML**  
Use free-space path loss as a physical seed and learn only the residual:

$$
L_{\mathrm{P.1812}}=L_{\mathrm{FSPL}}+\Delta L
$$

Candidate IDs and absolute coordinates are not used as predictive features.

### 5. External geographic transfer

The model specification is developed in Khulna, audited on held-out development candidates, frozen, and then transferred to Sylhet and Chattogram without target-city fine-tuning.

**Sylhet** is the primary external validation.

**Chattogram** is reported separately as an implementation-corrected external replication.

### 6. Verification-gated screening

Learned screening is evaluated at K = 512, 256, and 128. FSPL-only and repeated random candidate pools provide non-ML baselines.

Every reduced candidate pool is ultimately judged by the **exact physical reference and exact robust planning objective**.

For a more detailed implementation summary, see [`docs/research_depth.md`](docs/research_depth.md).

---

## Robustness and scientific audit

The private research archive contains completed analyses beyond the headline experiment:

| Audit | Scientific purpose |
|---|---|
| **Objective-weight sensitivity** | tests whether planning priorities alter objective and site identity |
| **Clutter-height sensitivity** | tests dependence on representative physical-environment assumptions |
| **Receiver-threshold sensitivity** | tests dependence on the coverage decision threshold |
| **Feature ablation** | separates FSPL, terrain, and land-cover feature value |
| **Source-neutral candidate audit** | tests whether candidate construction biases the robust solution |
| **Random baseline** | tests whether reduced-pool performance exceeds chance screening |
| **FSPL baseline** | tests whether a physics-only ranking is sufficient |
| **Surrogate-anchor audit** | bounds the role of the intermediate screening heuristic |
| **Correction chronology** | preserves an auditable record of the Chattogram CRS/unit correction |

A recurring result is that a robust objective can remain strong even when the **identity of selected sites changes substantially**. Objective quality and deployment identity are therefore reported separately.

---

## Chattogram correction status

Chattogram is **not** described as an untouched prospective validation.

A CRS/unit error was identified in surrogate feature engineering after the initial analysis. The corrected workflow:

- restored path geometry to projected metric coordinates;
- left the exact P.1812 physical matrix unchanged;
- did not retune the frozen ML model or hyperparameters;
- froze corrected screening pools before corrected exact verification.

For transparency, the domain is reported as an **implementation-corrected external replication**.

---

## Public executable demonstration

The complete manuscript-oriented implementation and exact study matrices remain private while the manuscript is unpublished.

The repository nevertheless contains a deterministic synthetic workflow demonstrating the public architecture:

**synthetic physical reference → ML surrogate → candidate screening → exact reduced-pool optimization → reference verification**

```bash
git clone https://github.com/preetopritam/verification-gated-geospatial-ai-planning.git
cd verification-gated-geospatial-ai-planning

python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate

pip install -e .[dev]
python -m vgsp.synthetic_demo
pytest -q
```

The automated suite currently contains **6 passing tests** covering the synthetic verification path and geospatial QA functions.

<details>
<summary><b>Show the synthetic software-demonstration figure</b></summary>

<br>

![Synthetic software demonstration](figures/synthetic_demo.png)

This is **not** a research result and contains no real study geography.

</details>

---

## Visualization assets

The README uses vector or GIS-native outputs rather than relying only on basic raster charts:

- **Figure 1:** Graphviz SVG architecture
- **Figure 2:** GeoPandas / Natural Earth GIS locator map + Plotly interactive version
- **Figure 3:** custom vector SVG external-validation dashboard
- **Figure 4:** custom vector SVG prediction-vs-planning analysis
- **Interactive versions:** [`figures/interactive/`](figures/interactive/)

---

## Transferable spatial decision-support methods

The application studied here is wireless planning, but the research architecture is broader:

| This project | Transferable analogue |
|---|---|
| alternative land-cover representations | alternative satellite / environmental representations |
| physical propagation model | process / numerical / environmental model |
| candidate sites | sensors, interventions, assets, sampling locations |
| robust site planning | uncertainty-aware spatial prioritization |
| surrogate screening | computational acceleration |
| exact verification | high-fidelity validation before action |

The transferable capability is building **geospatial AI pipelines in which heterogeneous spatial data, predictive models, and optimization must produce defensible decisions under uncertainty**.

---

## Technical stack

`Python` · `NumPy` · `Pandas` · `GeoPandas` · `Rasterio` · `PyProj` · `SciPy / HiGHS` · `scikit-learn` · `Plotly` · `Graphviz` · `SVG` · `Google Earth Engine` · `OpenStreetMap` · `ITU-R P.1812`

Data/model references: [`docs/data_sources.md`](docs/data_sources.md)

---

## Publication status

**Manuscript in preparation.**

The public repository intentionally withholds the full experimental notebooks, multi-million-link exact matrices, fitted research models, exact candidate identities, and unpublished screening/solver implementation.

Those materials remain in a private reproducibility archive pending manuscript release and applicable journal/data-license requirements.

---

## Researcher

**Pritam Kumar Das**

[GitHub](https://github.com/preetopritam) · [Google Scholar](https://scholar.google.com/citations?hl=en&user=nZ0Ys7EAAAAJ)
