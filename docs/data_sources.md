# Data and physical-model sources

| Source | Role | Public reference |
|---|---|---|
| ESA WorldCover 2020 | RF land-cover scenario | https://esa-worldcover.org/en/data-access |
| Google Dynamic World | RF land-cover scenario; 2020 annual mean probabilities → argmax | https://developers.google.com/earth-engine/datasets/catalog/GOOGLE_DYNAMICWORLD_V1 |
| Copernicus LCFM Land Cover 2020 | RF land-cover scenario | https://land.copernicus.eu/en/products/global-dynamic-land-cover/land-cover-2020-raster-10-m-global-annual |
| FABDEM | terrain/elevation support | https://data.bris.ac.uk/data/ |
| OpenStreetMap | infrastructure/planning support | https://www.openstreetmap.org/ |
| ITU-R P.1812 | path-specific propagation reference | https://www.itu.int/rec/R-REC-P.1812 |

## Version note

The experiments use **ITU-R P.1812-7** as the frozen physical reference because that was the study specification. P.1812-8 was approved later, in September 2025. The repository reports the version actually used rather than silently changing the physical reference after the experiments.
