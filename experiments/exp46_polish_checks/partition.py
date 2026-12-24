"""Retrospective partition check. Only page 3 digits enter the objective."""
import csv, json
from collections import Counter
import numpy as np
from probe_nulls import A,D,run,training,root
from pathlib import Path

def check():
    lm,p=training()
    with Path(__file__).with_name('initial_pairs.tsv').open(encoding='utf-8') as fp:
        train=[]; test=[]
        for r in csv.DictReader(fp,delimiter='\t'):
            t=r['join_from_previous']
            seq=train if r['page']=='3' else test
            if t:
                seq.append(t if len(t)==2 else '??')
            seq.extend(r['pairs'].split())
    sy=[x for x,c in Counter(train).most_common() if c>=3 and '?' not in x]
    ct=np.array([sy.index(x) if x in sy else -1 for x in train])
    results=[]
    for seed in range(470,500):
        best,bk=run(ct,len(sy),lm,p,3.15,seed,80000)
        k={x:A[y] if y>=0 else '' for x,y in zip(sy,bk)}
        dec=lambda ts: ''.join(k.get(x,'?') for x in ts)
        results.append(dict(score=float(best),seed=seed,key=k,train=dec(train),test=dec(test)))
    results.sort(key=lambda x:-x['score'])
    (D/'partition.json').write_text(json.dumps(results,indent=2))
    print(len(train),len(test),len(sy),results[0])

if __name__=='__main__': check()