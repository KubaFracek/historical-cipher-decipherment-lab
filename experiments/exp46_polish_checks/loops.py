"""Audit loop forms in the earlier transcription, no image files distributed."""
import csv
from collections import Counter
from pathlib import Path
HERE=Path(__file__).resolve().parent
SRC=HERE.parent/'exp45_sforza_review'
# Coordinates on the 1876 x 1275 local render, approximate loop centres.
CENTRES=[[479,121],[1322,144],[266,174],[457,220],[558,215],[611,218],[1027,234],[346,269],[653,311],[875,424],[920,424],[1436,449],[1111,482],[449,511],[1000,523],[1723,572],[1762,577],[713,564],[1325,592],[1426,596],[355,601],[946,657],[1275,680],[919,701],[1315,729],[1694,751],[373,738],[805,743],[865,742],[1415,782],[300,784],[542,789],[519,830],[696,886],[915,889],[1736,922],[457,930],[1024,991],[744,1030],[917,1033]]
PLAIN={10,11,12,16,18,21,22,24,25,27,28,30,33,37,38}
def audit():
    signs=[]
    words=[]
    with (SRC/'slots.tsv').open(encoding='utf-8-sig') as f:
        for slot in csv.DictReader(f,delimiter='\t'):
            if 'O' not in slot['signs']:
                continue
            result=slot['mechanical']
            for pos,c in enumerate(slot['signs'],1):
                if c!='O':
                    continue
                i=len(signs)+1
                x,y=CENTRES[i-1]
                plain=i in PLAIN
                v='b' if plain else 'h'
                form='no-right-bar' if plain else 'right-bar'
                if i in (6,15,29,33):
                    form+='?'
                signs.append((i,slot['line'],slot['position'],pos,x,y,form,v))
                result=result.replace('[b/h]',v,1)
            assert '[b/h]' not in result
            words.append((slot['line'],slot['position'],slot['signs'],result))
    assert len(signs)==len(CENTRES)
    return signs,words
if __name__=='__main__':
    signs,words=audit()
    for name,data,header in [('loop_locations',signs,'id line word char x y form value'),
                             ('loop_words',words,'line word signs proposal')]:
        with (HERE/(name+'.tsv')).open('w',encoding='utf-8',newline='') as f:
            writer=csv.writer(f,delimiter='\t',lineterminator='\n')
            writer.writerow(header.split())
            writer.writerows(data)
    print(Counter(r[-1] for r in signs))
    print(' '.join(t[-1] for t in words))
