"""Regional 1943 comparison only. No assumed key for 1944."""
from pathlib import Path
import csv
from collections import Counter
ROOT=Path(__file__).resolve().parent
def read_group_rows():
    with (ROOT/'AK.tsv').open(encoding='utf-8-sig') as file:
        return list(csv.DictReader(file,delimiter='\t'))

def san(x):
    if '?' in x:
        return '?'
    a,b=[(int(c)-1)%10 for c in x]
    alphabet='abcdefghijklłmnoprstuwyzż.'
    # The last row of the printed key omits ł between l and m.
    if a==9:
        alphabet=alphabet.replace('ł','')
    return alphabet[(alphabet.index('sanatorium'[a])+b-a)%len(alphabet)]
def check():
    control='75 96 28 44 65 20 37 79 19 21 93 06 84 61 91 22 74 25 56 17 58'.split()
    assert ''.join(map(san,control))=='organista.niekłanduży'
    rows=read_group_rows()
    for target in ['4889','4890','4891']:
        ts=[q for row in rows if row['target']==target for q in row['groups'].split()]
        assert all(len(q)==(2 if target=='4891' else 3) for q in ts)
        if target=='4891':
            for reverse in [False,True]:
                print('reversed' if reverse else 'direct',''.join(san(t[::-1] if reverse else t) for t in ts))
        else:
            print(target,len(ts),len(set(ts)),[q for q,n in Counter(ts).items() if n>1])
if __name__=='__main__':
    check()
