# Data and physical-model sources

| Source | Role in the study | Resolution / version | Reference |
|---|---|---|---|
| ESA WorldCover 2020 v100 | RF land-cover scenario | 10 m, 2020 | DOI `10.5281/zenodo.5571936` |
| Dynamic World V1 | RF land-cover scenario; 2020 annual mean probabilities → argmax | 10 m | Brown et al. (2022), DOI `10.1038/s41597-022-01307-4` |
| Copernicus LCFM Land Cover 2020 | RF land-cover scenario | 10 m, version 1 | DOI `10.2909/602507b2-96c7-47bb-b79d-7ba25e97d0a9` |
| FABDEM | terrain/elevation support | ~30 m | Hawker et al. (2022), DOI `10.1088/1748-9326/ac4d4f` |
| OpenStreetMap | roads / planning support | vector | © OpenStreetMap contributors, ODbL |
| ITU-R P.1812-7 | frozen standards-based propagation reference | 08/2023 | ITU Recommendation P.1812-7 |
| crc-covlib | P.1812 implementation | commit `62e7b871e28db6aaa93ab2e3864d9f89dd147a68` | Communications Research Centre Canada |

Full links are in [`references.md`](references.md).

## P.1812 version note

The experiments were frozen on **ITU-R P.1812-7 (08/2023)** and are reported against that exact model version for reproducibility.

**ITU-R P.1812-8 (09/2025) is now the in-force revision.** ITU also documents a short-path/small-scatter-angle caveat associated with the empirical troposcatter component in P.1812-7. This repository therefore describes P.1812-7 as a **standards-based computational reference**, not measured RF ground truth.

No experiment is silently re-run under P.1812-8 after the fact; a model-version sensitivity study would be a separate experiment.
