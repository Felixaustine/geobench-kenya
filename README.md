# GeoBench Kenya

An independent geospatial AI study by Felix Odhul (2026).

## Overview

This project started with a question: can pretrained satellite embeddings help classify land cover in parts of Kenya that a model has not seen during training? To explore it, I compared AlphaEarth Foundations embeddings with a conventional Sentinel-2 spectral baseline using 2021 Earth observation data and ESA WorldCover reference labels.

The benchmark uses 2,698 complete observations across nine land-cover classes. Both feature sets are evaluated on the same folds with a Random Forest classifier.

## Results

| Validation | Feature set | Accuracy | Macro F1 (fold SD) |
|---|---|---:|---:|
| Random | Sentinel-2 | 66.20% | 66.13% (1.62 pp) |
| Random | AlphaEarth | 85.14% | 85.12% (1.17 pp) |
| Spatial | Sentinel-2 | 61.99% | 61.29% (3.05 pp) |
| Spatial | AlphaEarth | 83.41% | 83.14% (2.45 pp) |

AlphaEarth achieved a 21.85 percentage-point advantage in spatial macro F1. Its performance declined by 1.98 points from random to spatial validation, compared with 4.84 points for Sentinel-2. These are descriptive comparisons, not significance tests.

### Class-level spatial results

Pooled out-of-fold F1 scores (distinct from mean fold F1):

| Class | Sentinel-2 | AlphaEarth |
|---|---:|---:|
| Tree cover | 0.528 | 0.804 |
| Shrubland | 0.482 | 0.776 |
| Grassland | 0.540 | 0.707 |
| Cropland | 0.481 | 0.735 |
| Built-up | 0.590 | 0.874 |
| Bare/sparse | 0.773 | 0.856 |
| Water | 0.937 | 0.959 |
| Herbaceous wetland | 0.554 | 0.838 |
| Mangroves | 0.686 | 0.953 |

Grassland and cropland remain comparatively difficult to distinguish. Water performs well with either representation.

## Visual results

![Mean macro F1 comparison](results/comparison.svg)

![Class-level spatial F1](results/class_comparison.svg)

The matrices below show pooled out-of-fold counts. Rows are WorldCover reference classes and columns are predictions. Darker cells indicate larger fractions of each reference class.

![AlphaEarth spatial confusion matrix](results/confusion_spatial_AlphaEarth.svg)

![Sentinel-2 spatial confusion matrix](results/confusion_spatial_Sentinel-2.svg)

Random validation matrices: [AlphaEarth](results/confusion_random_AlphaEarth.svg) and [Sentinel-2](results/confusion_random_Sentinel-2.svg). The corresponding count tables are in [results](results/).

### Where predictions go wrong

![Aggregated spatial error rates](results/spatial_error_grid.svg)

The map summarizes spatial out-of-fold prediction errors in 2-degree cells with at least 20 samples. It does not show individual point coordinates or administrative boundaries. The rates describe this balanced reference sample, not the error rate of all land in each cell. The [aggregate counts](results/spatial_error_grid.csv) are available for inspection.

## Data and methods

- [ESA WorldCover 2021](https://developers.google.com/earth-engine/datasets/catalog/ESA_WorldCover_v200): nine classes, 300 points per class, 100 m sampling grid, seed 42, with Kenya defined by FAO GAUL 2015 level 0.
- [AlphaEarth annual embeddings](https://developers.google.com/earth-engine/datasets/catalog/GOOGLE_SATELLITE_EMBEDDING_V1_ANNUAL): 64 features, sampled from the 2021 mosaic at 10 m.
- [Sentinel-2 SR Harmonized](https://developers.google.com/earth-engine/datasets/catalog/COPERNICUS_S2_SR_HARMONIZED): annual median reflectance for ten bands, retaining SCL classes 4, 5 and 6, scaled by 0.0001, processed in 2.5-degree regions at 20 m.
- Exports joined by sample ID, excluding two incomplete spectral observations from both experiments. Original reference coordinates retained; IDs, coordinates, labels and year excluded from predictors.
- Random Forest, 200 trees, balanced class weights, seed 42. Five-fold stratified random and stratified group CV with 1-degree geographic blocks. No same-block train/test overlap. All nine classes present in each test fold.

## Reproduction

The downstream workflow was successfully rerun from a fresh GitHub clone on Windows on 2 December 2026, using Python 3.13.14 and the original satellite exports. All four mean benchmark scores reproduced to the reported precision, and all three notebooks completed. See the [validation record](VALIDATION.md) for the checks and remaining limitations.

Raw and derived satellite CSVs and coordinate-level predictions are withheld from public distribution while upstream redistribution terms are reviewed. The local research package was used for the reported experiments. See [reproduction instructions](REPRODUCE.md) for installation, a synthetic smoke test, and the full workflow. The [Earth Engine scripts](earth_engine/) describe data acquisition; [Python scripts](src/) and [notebooks](notebooks/) implement the downstream analysis. [Aggregate benchmark results](results/summary.csv) are available without downloading satellite data. Geographic plots can be regenerated locally after obtaining the exports. The public figures above are aggregate outputs, not individual sample records.

## Limitations

WorldCover is a remotely sensed proxy label, not independent field ground truth. Balanced sampling does not represent national land-cover prevalence. Adjacent blocks may remain spatially correlated, and rare classes are geographically concentrated. The feature sets differ in dimension, resolution and source information, so the comparison cannot isolate architecture effects. AlphaEarth is used as a frozen feature extractor. One classifier, country and year do not establish generalization across Africa.

Future work could examine buffered regional splits, additional baselines, independent reference labels, other years and other countries.

## Data attribution

The AlphaEarth Foundations Satellite Embedding dataset is produced by Google and Google DeepMind. AlphaEarth and ESA WorldCover are CC BY 4.0; Sentinel-2 is governed by the Copernicus Sentinel data terms. FAO GAUL 2015 has specific non-commercial and institutional-use conditions. See [data availability and attribution](data/README.md) for details. No blanket license is assigned to third-party data.
