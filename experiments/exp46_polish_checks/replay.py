"""Replay R7531. Only the standard library and initial.tsv are required."""
from pathlib import Path
import re, csv
from collections import Counter

HERE=Path(__file__).resolve().parent
KEY="""a 69 82
b 48
c 24
d 90
e 35 77 74
f 59
g 64
h 96
i 16 44
k 87
l 37 70
m 98
n 52
o 15 28 26
p 60
r 55
s 12
t 88
u 51 58
w 20
x 92
y 49
z 66
- 10 14 18 22 33 36 40 46 54 61 67 76 83 85 89 99"""
M={q:c for c,*qs in map(str.split,KEY.splitlines()) for q in qs}
# Each entry has a literal old substring and a labelled working replacement.
# () = surplus digit, [] = proposed digit, {} = overt Polish.
PATCH={
'3.14':('668152','66[8]8152'),
'3.120':('66771','6677(1)'),
'1.4':('?2','[5]2'),
'1.6':('6959815888283','69[5]59815888283'),
'1.8':('tu przytym? y','Tu przybywszy? y'),
'1.13':('35512992449','355(1)2992449'),
'1.19':('do przestania','do przesłania?'),
'2.1':('4524435','(4)524435')}
def replay():
    carry=''
    result=[]
    freq=Counter()
    edits=set()
    with (HERE/'initial.tsv').open(encoding='utf-8-sig') as source:
        for r in csv.DictReader(source,delimiter='\t'):
            ref=r['page']+'.'+r['line']
            raw=r['tokens']
            s=raw
            if ref in PATCH:
                old,new=PATCH[ref]
                assert raw.count(old)==1,ref
                s=raw.replace(old,new)
                edits.add(ref)
            stream=re.findall(r'\{[^}]+\}|\[\d\]|\(\d\)|\d',s)
            assert ''.join(stream)==s
            pairs=[]
            plain=[]
            for t in stream:
                if t.startswith('('):
                    pairs.append(t)
                    plain.append('?')
                elif t.startswith('{'):
                    assert not carry
                    pairs.append(t)
                    plain.append(t)
                elif carry:
                    q=carry+t.strip('[]')
                    pairs.append(q)
                    freq[q]+=1
                    if M[q]!='-':
                        plain.append(M[q])
                    carry=''
                else:
                    carry=t.strip('[]')
            result.append((ref,raw,s,' '.join(pairs),carry,''.join(plain)))
    assert not carry and edits==set(PATCH) and set(freq)==set(M)
    return result,freq

if __name__=='__main__':
    rows,counts=replay()
    with (HERE/'replay.tsv').open('w',encoding='utf-8',newline='') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(['line','initial','annotated','groups','carry','output'])
        out.writerows(rows)
    for row in rows:
        print(row[0],row[-1])
    print(len(rows),sum(counts.values()),sum(counts[q] for q in counts if M[q]=='-'),counts)
