from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.metrics import ConfusionMatrixDisplay
ROOT=Path(__file__).resolve().parents[1]
def run():
    out=ROOT/'results'; d=pd.read_csv(ROOT/'data/integrated.csv'); p=pd.read_csv(out/'predictions.csv'); names=d.drop_duplicates('label').set_index('label').class_name.to_dict(); classes=sorted(names)
    for (scheme,model),t in p.groupby(['validation','model']):
        fig,ax=plt.subplots(figsize=(10,8)); ConfusionMatrixDisplay.from_predictions(t.truth,t.prediction,labels=classes,display_labels=[names[c] for c in classes],normalize='true',values_format='.2f',xticks_rotation=55,ax=ax,colorbar=False);ax.set_title(f'{scheme.title()} CV | {model} | row-normalized');fig.tight_layout();fig.savefig(out/f'confusion_{scheme}_{model}.png',dpi=150);plt.close(fig)
    fig,ax=plt.subplots(figsize=(9,7))
    for label,t in d.groupby('class_name'):ax.scatter(t.longitude,t.latitude,s=8,label=label,alpha=.7)
    ax.set(xlabel='Longitude (°)',ylabel='Latitude (°)',title='Kenya reference sample locations',aspect='equal');ax.legend(fontsize=7,loc='upper left',bbox_to_anchor=(1,1));fig.tight_layout();fig.savefig(out/'sample_locations.png',dpi=160);plt.close(fig)
    for model,t in p[p.validation=='spatial'].groupby('model'):
        fig,ax=plt.subplots(figsize=(7,7))
        for correct,g in t.groupby(t.truth==t.prediction):ax.scatter(g.longitude,g.latitude,s=10,label='Correct' if correct else 'Incorrect',alpha=.65)
        ax.set(xlabel='Longitude (°)',ylabel='Latitude (°)',title=f'{model}: spatial out-of-fold predictions',aspect='equal');ax.legend();fig.tight_layout();fig.savefig(out/f'spatial_errors_{model}.png',dpi=160);plt.close(fig)
    fig,ax=plt.subplots(figsize=(10,5)); frames=[]
    for model in ['Sentinel-2','AlphaEarth']:
        x=pd.read_csv(out/f'class_metrics_spatial_{model}.csv');frames.append(x.set_index('class').f1.rename(model))
    pd.concat(frames,axis=1).plot.bar(ax=ax,rot=35);ax.set_ylim(0,1);ax.set_ylabel('Pooled out-of-fold class F1');fig.tight_layout();fig.savefig(out/'class_comparison.png',dpi=160);plt.close(fig)
if __name__=='__main__':run()
