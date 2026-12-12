# Research depth and implementation evidence

## 1. Multi-source Earth-observation representation

The RF uncertainty study uses three operational 2020 land-cover representations: ESA WorldCover 2020, Dynamic World 2020 annual mean class probabilities followed by argmax classification, and Copernicus LCFM 2020. The products are harmonized into a common RF representation rather than treating any one source as ground truth.

## 2. Frozen standards-based propagation reference

Propagation is evaluated with **ITU-R P.1812-7 at 3.5 GHz** under a frozen engineering configuration. The model is treated as a **standards-based computational reference**, not measured RF ground truth.

| Domain | Candidates | Demands | Land-cover scenarios | Exact P.1812 evaluations |
|---|---:|---:|---:|---:|
| Sylhet | 1,565 | 2,911 | 3 | 13,667,145 |
| Chattogram | 1,028 | 1,803 | 3 | 5,560,452 |
| **External total** | — | — | — | **19,227,597** |

## 3. Robust spatial optimization

$$
z(S)=\min_{s \in \mathcal{S}}\frac{C_s(S)}{C_s^\star}
$$

where $C_s(S)$ is weighted coverage achieved by deployment $S$ under scenario $s$, $C_s^\star$ is the full-candidate optimum for scenario $s$, and $z(S)$ is the worst normalized scenario performance.

## 4. Direct and physics-seeded ML

**Direct ML** predicts P.1812 path loss directly from distance, terrain morphology, and land-cover/path features.

**FSPL-seeded residual ML** learns the residual around free-space path loss:

$$
L_{\mathrm{P.1812}}=L_{\mathrm{FSPL}}+\Delta L
$$

Candidate IDs and absolute coordinates are not used as predictive features.

## 5. Leakage-safe external screening chronology

The model specification is developed and audited in Khulna, then frozen. For external domains, the frozen model uses target-city geospatial/path features to form candidate pools. **Exact target-city P.1812 labels are not used for external candidate ranking.** The pools are frozen before exact target-city verification is opened.

## 6. External geographic transfer

**Sylhet** is the primary external validation domain. At K = 512, the candidate space is reduced by **67.3%** and the exact robust eight-site deployment is recovered.

**Chattogram** is an **implementation-corrected external replication**. At K = 256, the candidate space is reduced by **75.1%** and the exact robust eight-site deployment is recovered.

## 7. Prediction quality is not decision quality

At K = 128, FSPL-residual has lower mean external MAE in both external domains, while Direct has the higher exact robust objective. This establishes a deterministic ranking inversion, not a claim of a large practical performance separation.

## 8. Sensitivity and reviewer-oriented audits

The private archive contains completed analyses of planning-objective weighting, receiver threshold, representative clutter height, feature ablation, source-neutral candidate expansion, random/FSPL baselines, surrogate-anchor quality bounds, implementation chronology, and artifact hashes.

## 9. Reproducibility discipline

The experimental archive includes frozen model specifications, candidate-pool hashes, exact physical-matrix hashes, restart-safe checkpoints, external-city freeze manifests, and correction chronology.

See [`references.md`](references.md) and [`limitations.md`](limitations.md).
