# Validation status

On 1 December 2026, the local research package was rerun with Python 3.13.5, NumPy 2.3.5, pandas 2.2.3, scikit-learn 1.8.0 and matplotlib 3.10.8. Preparation produced 2,698 rows and 80 columns. All four mean macro F1 scores reproduced to two decimal percentage points (66.13%, 85.12%, 61.29%, 83.14%). The synthetic smoke test also completed. Synthetic scores are not research evidence.

The local package is not a fresh GitHub clone. The published Earth Engine scripts and notebooks have not been independently rerun end to end. Raw datasets and point-level predictions remain local. The aggregate spatial error grid uses 2-degree cells with at least 20 samples; no point coordinates are included.
