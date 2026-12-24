"""Direct test of the Wąsowicz alphabet and two explicit negative controls."""
from collections import Counter
import csv, re
from pathlib import Path

HERE=Path(__file__).resolve().parent
# R7501, with l/ł as in the project's targets/wasowicz1662/key.tsv.
K=dict(zip('12 13 21 22 23 25 28 30 33 34 35 38 40 41 52 53 63 68 69 70 72 88 90 92 96'.split(),
           'ęzgbketldmrpłcnafąyowhius'))
def check():
    with (HERE/'initial440.tsv').open(encoding='utf-8-sig') as f:
        rows=[(r['line'],r['tokens']) for r in csv.DictReader(f,delimiter='\t')]
    spans=[s.split() for _,line in rows for s in line.split('/')]
    all_groups=sum(spans,[])
    print('groups, types, uncertain, >100:',len(all_groups),len(set(all_groups)),sum('?' in t for t in all_groups),sum(int(t)>100 for t in all_groups if t.isdigit()))
    for size in (4,3,2):
        counts=Counter(tuple(span[i:i+size]) for span in spans for i in range(len(span)-size+1))
        print(size, [k for k,n in counts.items() if n>=2])
    for name in ['as written','last two digits','regroup in twos']:
        n=hits=longest=0
        print(name)
        for ref,line in rows:
            vals=[]
            for text in line.split('/'):
                groups=text.split()
                if name=='last two digits':
                    groups=[t[-2:] for t in groups]
                if name=='regroup in twos':
                    groups=re.findall('.{1,2}',''.join(groups))
                val=''.join(K.get(t,'?') for t in groups)
                vals.append(val)
                n+=len(groups)
                hits+=len(val)-val.count('?')
                longest=max(longest,*map(len,val.split('?')))
            print(ref,' / '.join(vals))
        print(hits,n,longest)
if __name__=='__main__':check()
