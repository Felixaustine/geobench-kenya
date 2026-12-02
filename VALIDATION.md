# Validation status

On 1 December 2026, the local research package was rerun with Python 3.13.5, NumPy 2.3.5, pandas 2.2.3, scikit-learn 1.8.0 and matplotlib 3.10.8. Preparation produced 2,698 rows and 80 columns. All four mean macro F1 scores reproduced to two decimal percentage points (66.13%, 85.12%, 61.29%, 83.14%). The synthetic smoke test also completed. Synthetic scores are not research evidence.

The local package is not a fresh GitHub clone. The published Earth Engine scripts and notebooks have not been independently rerun end to end. Raw datasets and point-level predictions remain local. The aggregate spatial error grid uses 2-degree cells with at least 20 samples; no point coordinates are included.

## Fresh-clone verification — 2 December 2026

The repository was cloned on Windows and executed in a clean virtual environment using Python 3.13.14. `pip check` reported no broken requirements. The synthetic smoke test, preparation, benchmark, visualization and aggregate error scripts completed successfully. Preparation returned (2698, 80).

| Validation | Model | Mean accuracy | Mean macro F1 |
|---|---|---:|---:|
| Random | AlphaEarth | 0.851368 | 0.851201 |
| Random | Sentinel-2 | 0.661977 | 0.661312 |
| Spatial | AlphaEarth | 0.834064 | 0.831396 |
| Spatial | Sentinel-2 | 0.619877 | 0.612894 |

All four confusion matrix CSVs produced no differences in `git diff` against the cloned versions. The 18 published spatial grid rows matched the local output. Nine PNG figures were generated. All three notebooks completed using `jupyter nbconvert --to notebook --execute --inplace`. Windows event-loop and local kernel transport warnings did not prevent execution.

This verifies downstream computational reproducibility using the original exports, based on the operator's terminal output. It does not independently validate WorldCover labels, verify pixel-level geographic accuracy, or establish reproducibility of a new Earth Engine export. The condensed acquisition scripts have not been rerun. Raw data, point-level predictions and executed notebooks remain local pending redistribution review.
