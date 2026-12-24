"""EXP46. Scoring historical two-digit substitution with optional nulls."""
import csv, json, random, re, sys, unicodedata
from collections import Counter
from pathlib import Path
import numpy as np
from numba import njit

root = Path(__file__).resolve().parents[2]
D=root/'scratch/exp46'
D.mkdir(exist_ok=True)
A="abcdefghiklmnoprstuwyz"
def tokens():
    result=[]
    with (Path(__file__).with_name('initial_pairs.tsv')).open(encoding='utf-8') as fp:
        for r in csv.DictReader(fp,delimiter='\t'):
            t=r['join_from_previous']
            if t:
                result.append(t if len(t)==2 else '??')
            result.extend(r['pairs'].split())
    return result

@njit(cache=True)
def score(ct,k,lm,prior,reward):
    a=b=c=-1
    s=0.
    cnt=np.zeros(len(prior))
    nn=0
    kept=0
    for z in ct:
        if z<0:
            a=b=c=-1
            continue
        y=k[z]
        if y==-1:
            nn+=1
            continue
        if a>=0:s+=lm[a,b,c,y]+reward
        a,b,c=b,c,y
        cnt[y]+=1
        kept+=1
    if nn>len(ct)*.30:s-=10*(nn-len(ct)*.30)
    for i in range(len(prior)):
        if cnt[i]:s-=1.4*cnt[i]*np.log(cnt[i]/(kept*prior[i]))
    return s

@njit(cache=True)
def run(ct,ln,lm,prior,reward,seed,steps):
    np.random.seed(seed)
    k=np.random.randint(0,len(prior),ln)
    best=cur=score(ct,k,lm,prior,reward)
    bk=k.copy()
    for i in range(steps):
        a,b=np.random.randint(ln),np.random.randint(ln)
        u,v=k[a],k[b]
        if np.random.rand()<.5:
            k[a],k[b]=v,u
        else:
            k[a]=-1 if np.random.rand()<.13 else np.random.randint(len(prior))
        if k[a]==u:continue
        r=score(ct,k,lm,prior,reward)
        if r>=cur or np.random.rand()<np.exp((r-cur)/(.12+12*(1-i/steps)**3)):
            cur=r
            if r>best:
                best=r
                bk=k.copy()
        else:
            k[a],k[b]=u,v
    return best,bk

def training():
    corpus=(D.parent/'corpora_raw/polish.txt').read_text(encoding="utf-8")
    corpus=''.join(c for c in unicodedata.normalize("NFD",corpus.lower().replace("ł","l").replace("j","i")) if c in A)
    idx={c:i for i,c in enumerate(A)}
    x=np.array([idx[c] for c in corpus[25000:]])
    m=np.zeros((len(A),)*4)
    np.add.at(m,(x[:-3],x[1:-2],x[2:-1],x[3:]),1)
    tri=m.sum(3)
    bi=tri.sum(2)
    u=bi.sum(1)+.5
    p=u/u.sum()
    p2=(bi+20*p)/(bi.sum(1,keepdims=True)+20)
    p3=(tri+8*p2[None])/(tri.sum(2,keepdims=True)+8)
    p4=(m+5*p3[None])/(m.sum(3,keepdims=True)+5)
    return np.log(p4),p

def study():
    corpus=(D.parent/'corpora_raw/polish.txt').read_text(encoding="utf-8")
    corpus=''.join(c for c in unicodedata.normalize("NFD",corpus.lower().replace("ł","l").replace("j","i")) if c in A)
    lm,p=training()
    rng=random.Random(46)
    T=tokens()
    ctl=[]
    plain=''
    j=5000
    while len(ctl)<len(T):
        if rng.random()<.14:
            ctl.append('#'+str(rng.randrange(6)))
        else:
            c=corpus[j]
            ctl.append(c+str(rng.randrange(max(1,round(35*p[A.index(c)])))))
            plain+=c
            j+=1
    shuffled=T[:]
    rng.shuffle(shuffled)
    for kind,ts in [('control',ctl),('real',T),('shuffle',shuffled)]:
        sy=[x for x,c in Counter(ts).most_common() if c>=3 and '?' not in x]
        ct=np.array([sy.index(x) if x in sy else -1 for x in ts])
        for reward in (3.15,3.8):
            results=[]
            for seed in range(10):
                best,bk=run(ct,len(sy),lm,p,reward,seed+460,80000)
                k={x:A[y] if y>=0 else '' for x,y in zip(sy,bk)}
                guess=''.join(k.get(x,'?') for x in ts)
                hits=sum((k.get(t)==('' if t[0]=='#' else t[0])) for t in ts) if kind=='control' else None
                results.append(dict(score=float(best),seed=seed+460,key=k,decoded=guess,hits=hits))
            results.sort(key=lambda x:-x['score'])
            (D/f'{kind}_{reward}.json').write_text(json.dumps(results,indent=2))
            r=results[0]
            print(kind,reward,len(ts),len(sy),round(r['score'],2),r['hits'],len(r['decoded']),r['decoded'][:115],flush=True)

if __name__=='__main__':study()