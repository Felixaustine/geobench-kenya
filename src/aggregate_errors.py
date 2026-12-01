"""Summarize spatial out-of-fold errors without publishing individual locations."""
import argparse
import numpy as np
import pandas as pd

def aggregate(path, output):
    p = pd.read_csv(path)
    p = p.loc[p.validation.eq('spatial')].copy()
    p['longitude_lower'] = (np.floor(p.longitude / 2) * 2).astype(int)
    p['latitude_lower'] = (np.floor(p.latitude / 2) * 2).astype(int)
    p['correct'] = p.truth.eq(p.prediction)
    keys = ['longitude_lower', 'latitude_lower']
    a = p.groupby(keys + ['model']).correct.agg(n='size', correct='sum').reset_index()
    counts = a.pivot(index=keys, columns='model', values='n')
    correct = a.pivot(index=keys, columns='model', values='correct')
    assert counts['AlphaEarth'].equals(counts['Sentinel-2'])
    result = pd.DataFrame({'n': counts['AlphaEarth'], 'alphaearth_correct': correct['AlphaEarth'], 'sentinel2_correct': correct['Sentinel-2']})
    result.loc[result.n >= 20].reset_index().to_csv(output, index=False)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', default='results/predictions.csv')
    parser.add_argument('--output', default='results/spatial_error_grid.csv')
    args = parser.parse_args()
    aggregate(args.input, args.output)
