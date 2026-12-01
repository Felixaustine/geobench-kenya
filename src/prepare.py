from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

def prepare():
    data = ROOT / 'data'
    results = ROOT / 'results'
    results.mkdir(exist_ok=True)
    r, a, s = [pd.read_csv(data / f'geobench_kenya_{x}_2021.csv') for x in ['reference', 'alphaearth', 'sentinel2']]
    for t in [r, a, s]:
        assert t.sample_id.is_unique and t.sample_id.notna().all()
    for t in [a, s]:
        assert set(r.sample_id) == set(t.sample_id)
        assert r.set_index('sample_id').label.sort_index().equals(t.set_index('sample_id').label.sort_index())
    ae = [f'A{i:02d}' for i in range(64)]
    s2 = 'B2 B3 B4 B5 B6 B7 B8 B8A B11 B12'.split()
    d = r.merge(a[['sample_id'] + ae], on='sample_id', validate='one_to_one').merge(s[['sample_id'] + s2], on='sample_id', validate='one_to_one')
    keep = np.isfinite(d[ae + s2]).all(axis=1)
    d.loc[~keep, ['sample_id', 'label', 'class_name']].to_csv(results / 'excluded.csv', index=False)
    d = d.loc[keep].reset_index(drop=True)
    assert not d[['longitude', 'latitude']].duplicated().any()
    d.to_csv(data / 'integrated.csv', index=False)
    print(d.shape)
    return d

if __name__ == '__main__':
    prepare()
