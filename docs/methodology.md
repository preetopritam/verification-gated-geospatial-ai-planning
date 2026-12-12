# Methodological overview

The study combines three layers of evidence:

1. **Physical reference:** link performance is computed with ITU-R P.1812 under alternative land-cover representations.
2. **Surrogate screening:** frozen ML models are used to reduce the candidate search space.
3. **Decision verification:** reduced candidate pools are evaluated again with the exact physical matrices and robust optimization.

The key design rule is that surrogate predictions are intermediate computational evidence, not final engineering certification.

## Public/private boundary

This public repository deliberately omits the unpublished candidate-ranking implementation, exact candidate identities, full propagation matrices, fitted model binaries, and internal optimization scripts.

The included synthetic demonstration uses a generic single-site screening rule and exhaustive optimization on a small artificial problem. It is designed to demonstrate software architecture and verification logic, not to reproduce the manuscript's novel implementation.
