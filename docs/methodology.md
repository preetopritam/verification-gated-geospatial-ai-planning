# Methodological overview

The study separates **model development**, **external screening**, and **exact verification**.

## 1. Development and model freeze

Khulna provides the exact P.1812-7 training targets used to develop two surrogate formulations: Direct ML and FSPL-seeded residual ML. Spatial validation and a held-out candidate audit are performed in the development domain. The model specification is then frozen.

## 2. External candidate screening

For Sylhet and Chattogram, the frozen surrogates operate on target-city geospatial/path features to rank and screen candidates.

**Exact target-city P.1812 labels are not used to rank the external candidate pools.**

Pools are frozen at K = 512, 256, and 128 before exact verification.

## 3. Exact verification

After each candidate pool is frozen, exact target-city P.1812 matrices are used and exact robust optimization is solved inside the frozen pool. The result is then compared with the full-candidate reference solution.

> Surrogate predictions are intermediate computational evidence, not engineering certification.

## Robust objective

$$
z(S)=\min_{s \in \mathcal{S}}\frac{C_s(S)}{C_s^\star}
$$
