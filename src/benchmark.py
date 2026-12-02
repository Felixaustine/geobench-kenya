"""Paired random and spatial cross-validation."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedKFold, StratifiedGroupKFold
from sklearn.metrics import accuracy_score, f1_score, confusion_matrix
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

S2 = ['B2','B3','B4','B5','B6','B7','B8','B8A','B11','B12']
AE = [f'A{i:02}' for i in range(64)]
NAMES = {10:'Trees',20:'Shrubland',30:'Grassland',40:'Cropland',50:'Built-up',60:'Bare/sparse',70:'Snow/ice',80:'Water',90:'Herbaceous wetland',95:'Mangroves',100:'Moss/lichen'}

def run(df, out, block_deg=.5, synthetic=False):
    out=Path(out); out.mkdir(parents=True,exist_ok=True)
    required=['label','longitude','latitude']+S2+AE
    df=df[required].replace([np.inf,-np.inf],np.nan).dropna().drop_duplicates(['longitude','latitude']).reset_index(drop=True)
    y=df.label.astype(int).to_numpy()
    if not set(y).issubset(NAMES): raise ValueError('Unknown WorldCover label')
    groups=(np.floor(df.longitude/block_deg).astype(int).astype(str)+'_'+np.floor(df.latitude/block_deg).astype(int).astype(str)).to_numpy()
    classes=np.unique(y)
    if len(classes)<2 or min(pd.Series(y).value_counts())<5 or len(set(groups))<5: raise ValueError('Need at least two classes, five samples per class, and five spatial blocks')
    rows=[]; preds=[]
    for scheme,splitter in [('random',StratifiedKFold(5,shuffle=True,random_state=42)),('spatial',StratifiedGroupKFold(5,shuffle=True,random_state=42))]:
        for fold,(tr,te) in enumerate(splitter.split(df, y, groups if scheme == 'spatial' else None),1):
            if scheme=='spatial': assert not set(groups[tr])&set(groups[te])
            for name,cols in [('Sentinel-2',S2),('AlphaEarth',AE)]:
                model=RandomForestClassifier(n_estimators=200,class_weight='balanced',random_state=42,n_jobs=4)
                model.fit(df.iloc[tr][cols],y[tr]); p=model.predict(df.iloc[te][cols])
                rows.append(dict(validation=scheme,model=name,fold=fold,accuracy=accuracy_score(y[te],p),macro_f1=f1_score(y[te],p,labels=np.unique(y[te]),average='macro',zero_division=0),train_n=len(tr),test_n=len(te),test_classes=len(set(y[te])),unseen_test_classes=len(set(y[te])-set(y[tr]))))
                preds.append(pd.DataFrame(dict(validation=scheme,model=name,fold=fold,truth=y[te],prediction=p,longitude=df.longitude.iloc[te].to_numpy(),latitude=df.latitude.iloc[te].to_numpy(),block=groups[te])))
    metrics=pd.DataFrame(rows); pred=pd.concat(preds,ignore_index=True)
    metrics.to_csv(out/'fold_metrics.csv',index=False); pred.to_csv(out/'predictions.csv',index=False)
    summary=metrics.groupby(['validation','model'])[['accuracy','macro_f1']].agg(['mean','std']); summary.to_csv(out/'summary.csv')
    for (scheme,name),p in pred.groupby(['validation','model']):
        cm=confusion_matrix(p.truth,p.prediction,labels=classes); pd.DataFrame(cm,index=classes,columns=classes).to_csv(out/f'confusion_{scheme}_{name}.csv')
        pd.DataFrame([{'class':NAMES[c],'support':int((p.truth==c).sum()),'f1':f1_score(p.truth==c,p.prediction==c,zero_division=0)} for c in classes]).to_csv(out/f'class_metrics_{scheme}_{name}.csv',index=False)
    fig,ax=plt.subplots(figsize=(7,4)); metrics.groupby(['validation','model']).macro_f1.mean().unstack().plot.bar(ax=ax,rot=0); ax.set_ylim(0,1); ax.set_ylabel('Mean fold macro F1'); ax.set_title('SYNTHETIC SMOKE TEST' if synthetic else 'Kenya 2021: WorldCover agreement'); fig.tight_layout(); fig.savefig(out/'comparison.png',dpi=160); plt.close(fig)
    (out/'status.txt').write_text('SYNTHETIC TEST ONLY - NOT SCIENTIFIC RESULTS\n' if synthetic else 'Real input CSV supplied by operator; provenance must be verified.\n')
    print(summary)

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--input'); p.add_argument('--out',default='results'); p.add_argument('--block-deg',type=float,default=.5); p.add_argument('--smoke-test',action='store_true'); a=p.parse_args()
    if a.block_deg<=0: p.error('block size must be positive')
    if a.smoke_test:
        rng=np.random.default_rng(42); n=600; y=rng.choice([10,30,40,50,80],n); df=pd.DataFrame(rng.normal(size=(n,74)),columns=S2+AE); df['label']=y; df['longitude']=rng.uniform(34,40,n); df['latitude']=rng.uniform(-4,4,n); run(df,'smoke_test_results',a.block_deg,True)
    elif a.input: run(pd.read_csv(a.input),a.out,a.block_deg)
    else: p.error('provide --input or --smoke-test')
