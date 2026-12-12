# Research depth and implementation evidence

This page summarizes the technical work behind the public-facing results. It is intentionally more detailed than the README while withholding the unpublished candidate-ranking implementation and exact site identities.

## 1. Multi-source Earth-observation representation

The RF uncertainty model uses three operational land-cover representations for the same nominal 2020 period:

- ESA WorldCover 2020;
- Dynamic World 2020 annual mean class probabilities followed by argmax classification;
- Copernicus Land Cover and Forest Monitoring (LCFM) 2020.

The products are harmonized into a common RF representation rather than treating any one source as ground truth. Terrain and planning support layers include FABDEM and OpenStreetMap-derived features.

The scientific question is not “which map is correct?” but:

> How much can a deployment decision change when the environmental representation feeding the physical model changes?

## 2. Physical reference model

Propagation is evaluated with ITU-R P.1812-7 at 3.5 GHz using a frozen engineering configuration. Terrain and representative clutter are sampled along candidate-to-demand paths.

The final engineering authority is the physical model, not the learned surrogate.

| Domain | Candidates | Demands | Land-cover scenarios | Exact P.1812 evaluations |
|---|---:|---:|---:|---:|
| Sylhet | 1,565 | 2,911 | 3 | 13,667,145 |
| Chattogram | 1,028 | 1,803 | 3 | 5,560,452 |
| **External total** | — | — | — | **19,227,597** |

## 3. Robust spatial optimization

For each land-cover scenario, a source-specific maximum-coverage problem provides the scenario reference optimum. Robust planning maximizes the worst normalized performance across scenarios under a fixed site budget.

For deployment \(S\):

$$
z(S)=\min_{s \in \mathcal{S}}\frac{C_s(S)}{C_s^\star}
$$

where \(C_s(S)\) is weighted coverage in scenario \(s\) and \(C_s^*\) is that scenario's full-candidate optimum.

## 4. Direct and physics-seeded ML

Two frozen surrogate formulations are evaluated.

**Direct ML:** predict P.1812 path loss directly from distance, terrain morphology and land-cover/path features.

**FSPL-seeded residual ML:** use free-space path loss as a physical baseline and learn only the residual:

$$
L_{\mathrm{P.1812}}=L_{\mathrm{FSPL}}+\Delta L
$$

No candidate IDs or absolute coordinates are used as predictive features.

The development workflow uses spatial validation, a held-out candidate audit, then refits on the complete development candidate set before external-city evaluation.

## 5. Surrogate screening is not certification

The learned models reduce the candidate search space. Candidate pools are frozen before exact verification.

External screening budgets:

- K = 512
- K = 256
- K = 128

Baselines include FSPL-only screening and repeated random candidate pools.

Every reported reduced-pool deployment is then re-evaluated using exact P.1812 matrices and exact robust optimization.

## 6. External geographic transfer

**Sylhet** is the primary external validation domain. At K = 512, the candidate space is reduced by **67.3%** and the exact robust eight-site deployment is recovered.

**Chattogram** is reported separately as an **implementation-corrected external replication**. At K = 256, the candidate space is reduced by **75.1%** and the exact robust eight-site deployment is recovered.

## 7. Prediction quality is not decision quality

The experiments contain deterministic cases in which the surrogate with lower mean link prediction error is not the surrogate with the better downstream robust planning objective.

At K = 128:

| Domain | Lower mean external MAE | Higher exact robust objective |
|---|---|---|
| Sylhet | FSPL-residual | Direct |
| Chattogram | FSPL-residual | Direct |

This supports the evaluation hierarchy:

> prediction accuracy ≠ site-identity recovery ≠ robust planning quality

The objective differences are small; the result demonstrates a **ranking inversion**, not a claim of a large practical performance separation.

## 8. Sensitivity and reviewer-oriented audits

The private research archive also contains completed analyses of:

- planning-objective weighting;
- receiver threshold;
- representative clutter height;
- feature ablation;
- source-neutral candidate expansion;
- random and FSPL screening baselines;
- surrogate-anchor quality bounds;
- implementation chronology and artifact hashes.

## 9. Reproducibility discipline

The experimental archive includes:

- frozen model specifications;
- candidate-pool hashes;
- exact physical-matrix hashes;
- restart-safe row checkpoints;
- external-city freeze manifests;
- correction chronology;
- separate public and private release boundaries.

The public GitHub repository is therefore a **portfolio/reproducibility interface**, not the entire unpublished experiment archive.
