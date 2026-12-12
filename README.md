# Verification-Gated Geospatial AI for Robust Wireless Site Planning

**Independent research · manuscript in preparation**

**Researcher:** Pritam Kumar Das · GitHub: `preetopritam` · Google Scholar profile linked from the author's GitHub projects.

This project studies machine-learning-assisted spatial planning under alternative land-cover representations. It combines multi-source Earth-observation data, terrain information, ITU-R P.1812 propagation modeling, surrogate learning, robust site-selection optimization, and exact downstream verification.

The central question is:

> **Can a learned surrogate reduce a large spatial search problem without allowing surrogate error to determine the final engineering decision?**

Models developed in Khulna were transferred to Sylhet and Chattogram without target-city fine-tuning. The public results show substantial candidate-space reduction while preserving the reference robust deployment. The experiments also contain deterministic cases where a lower link-level prediction error does **not** imply a better downstream planning objective.

The complete unpublished research implementation is retained privately while the manuscript is in preparation. This repository provides selected results, public-safe technical documentation, tested geospatial utilities, and a synthetic end-to-end demonstration.

## Selected results

| External domain | Role | Full candidates | Verified pool | Reduction | Reference deployment recovered |
|---|---|---:|---:|---:|---|
| Sylhet | Primary external validation | 1,565 | 512 | **67.3%** | Yes |
| Chattogram | Implementation-corrected replication | 1,028 | 256 | **75.1%** | Yes |

![External candidate reduction](figures/external_candidate_reduction.png)

A second result is decision-oriented rather than prediction-oriented: in both external domains, the residual surrogate achieved lower average link MAE while Direct ML produced the larger robust planning objective at the aggressive \(K=128\) screen.

![Prediction vs planning discordance](figures/prediction_planning_discordance.png)

This supports the distinction:

**prediction accuracy ≠ site-identity recovery ≠ downstream planning quality**

## Research workflow

```mermaid
flowchart LR
    A[Multi-source Earth-observation layers] --> B[Spatial harmonization and QA]
    B --> C[Physical reference model]
    C --> D[ML surrogate]
    D --> E[Candidate screening]
    E --> F[Robust constrained planning]
    F --> G[Exact physical verification]
```

The surrogate is therefore treated as a **screening mechanism**, not as the engineering authority.

The robust planning objective is dimensionless. For a selected site set \(S\),
each land-cover scenario \(s\) contributes a weighted coverage value \(C_s(S)\),
which is normalized by that scenario's full-candidate optimum \(C_s^*\). The
reported robust objective is the worst normalized scenario performance:

\[
z(S)=\min_s \frac{C_s(S)}{C_s^*}.
\]

Values closer to 1 indicate that the deployment preserves a larger fraction of
each scenario-specific reference optimum.

## Public technical demonstration

The repository includes a small synthetic demonstration that follows the same public architecture without reproducing the unpublished candidate-ranking method or research optimization implementation.

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -e .[dev]
python -m vgsp.synthetic_demo
pytest -q
```

The demo generates an artificial spatial problem, fits a standard gradient-boosting surrogate, screens the candidate set, solves a small exact robust selection problem, and verifies the reduced solution against the synthetic reference.

![Synthetic demonstration](figures/synthetic_demo.png)

> The synthetic figure is **not** a research result and uses no real study geography.

## Technical scope demonstrated

- **Earth observation / GIS:** ESA WorldCover, Dynamic World, LCFM/Copernicus, FABDEM, OpenStreetMap-derived layers
- **Geospatial engineering:** raster/vector integration, CRS transformation, categorical harmonization, NoData QA, metric path geometry
- **Machine learning:** direct and physics-seeded residual surrogates, spatial validation, held-out audit, external geographic transfer
- **Decision support:** robust constrained planning across alternative environmental representations
- **Verification:** exact P.1812 evaluation and exact downstream optimization of frozen candidate pools
- **Reproducibility:** frozen configurations, artifact hashes, restart-safe checkpoints, and explicit correction records

## External-validation status

**Sylhet** is the primary external validation domain.

**Chattogram** is reported separately as an **implementation-corrected external replication**. A CRS/unit error in surrogate feature engineering was identified after initial analysis; the feature engine was corrected without retraining or changing the frozen ML specification, corrected screening pools were frozen, and final evaluation was performed against the unchanged exact physical reference.

This distinction is retained deliberately rather than presenting Chattogram as an untouched prospective test.

## Environmental / agricultural relevance

Although the application studied here is wireless planning, the transferable methods are geospatial: multi-source Earth-observation harmonization, geographic model transfer, uncertainty-aware optimization, and verification of model-assisted decisions. These are directly applicable to environmental monitoring, risk mapping, sensing-network placement, and spatial management decision support.

The repository does **not** claim completed hydrologic calibration, UAV field campaigns, IoT deployment, or web-dashboard development.

## Repository structure

```text
.
├── README.md
├── CITATION.cff
├── LICENSE
├── pyproject.toml
├── requirements.txt
├── src/vgsp/
│   ├── geospatial_qa.py
│   └── synthetic_demo.py
├── examples/
├── tests/
├── figures/
├── results/
└── docs/
```

## Availability

The full experimental notebooks, multi-million-link physical matrices, fitted model binaries, exact candidate identities, and unpublished ranking/solver implementation remain in a private reproducibility archive pending manuscript release.

Selected technical material can be shared privately with prospective research supervisors where appropriate.

## Authorship and contribution

This repository presents the independent research of **Pritam Kumar Das**.
The public repository was prepared from the author's private experimental
archive and contains selected results plus a publication-safe demonstration.
The complete manuscript-oriented implementation remains private while the work
is in preparation.

Author profiles:
- GitHub: `preetopritam`
- Google Scholar: author profile ID `nZ0Ys7EAAAAJ`
