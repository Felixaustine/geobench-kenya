# Running the project

Use Python 3.13 in a virtual environment. From the repository root run:

```bash
python -m pip install -r requirements.txt
python src/benchmark.py --smoke-test --block-deg 1
```

The smoke test uses synthetic data and writes to `smoke_test_results/`. It is not a scientific result. For the actual benchmark, follow [Earth Engine instructions](earth_engine/README.md) and place the three CSV exports in `data/`, then run:

```bash
python src/prepare.py
python src/benchmark.py --input data/integrated.csv --out results --block-deg 1
python src/visualize.py
```

Alternatively run notebooks 01–03 in order. The visualization script generates all four confusion matrices, class-level comparisons and geographic error plots locally. The raw CSVs and coordinate-level outputs remain local pending redistribution review. Exact upstream regeneration depends on the Earth Engine catalog and reference sampling behavior.
