# Data availability

The three input CSVs are not included in the public repository. You can generate them using the [Earth Engine scripts](../earth_engine/README.md). If you already have the exports, copy them into this directory in your local clone:

- `geobench_kenya_reference_2021.csv`
- `geobench_kenya_alphaearth_2021.csv`
- `geobench_kenya_sentinel2_2021.csv`

Run `python src/prepare.py` from the repository root to create `data/integrated.csv`. The CSVs are excluded by `.gitignore`. You can inspect [aggregate results](../results/) or run the synthetic smoke test without these files.

## Source terms

- [AlphaEarth Foundations Satellite Embedding](https://developers.google.com/earth-engine/datasets/catalog/GOOGLE_SATELLITE_EMBEDDING_V1_ANNUAL): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The AlphaEarth Foundations Satellite Embedding dataset is produced by Google and Google DeepMind. The study samples the 2021 embeddings at reference points.
- [ESA WorldCover 2021 v200](https://doi.org/10.5281/zenodo.7254221): CC BY 4.0. Zanaga et al. (2022), ESA WorldCover 10 m 2021 v200. Used as proxy labels and sampled on a 100 m grid.
- [Sentinel-2 SR Harmonized](https://developers.google.com/earth-engine/datasets/catalog/COPERNICUS_S2_SR_HARMONIZED): Copernicus Sentinel data terms. Contains modified Copernicus Sentinel data (2021); cloud-masked and reduced to annual median reflectance.
- [FAO GAUL 2015](https://developers.google.com/earth-engine/datasets/catalog/FAO_GAUL_2015_level0): used only to select Kenya as the study area. Catalog terms restrict use to non-commercial purposes and specify authorized institutions. No boundary geometry is distributed here.

The catalog terms were reviewed on 1 December 2026. Because the full GAUL and Sentinel terms and their applicability to the combined point sample have not been fully resolved, we are retaining the local-only CSV policy. This is a conservative publication decision, not a claim that all derived data are prohibited from redistribution.
