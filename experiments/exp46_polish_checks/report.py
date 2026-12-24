"""Build the draft locally. No upload or API call."""
from pathlib import Path
from replay import HERE,KEY,replay
import csv
from io import StringIO

def render():
    tab=StringIO()
    out=csv.writer(tab,delimiter='\t',lineterminator='\n')
    out.writerow(['line','initial','annotated','groups','carry','output'])
    out.writerows(replay()[0])
    content=(HERE/'template.md').read_text(encoding='utf-8')
    return content.replace('@KEY@',KEY).replace('@ROWS@',tab.getvalue().strip())
if __name__=='__main__':
    dest=HERE.parents[1]/'scratch/cyphersolver/445'
    dest.mkdir(exist_ok=True,parents=True)
    s=render()
    assert len(s)<65000 and '![' not in s and 'data:image' not in s
    (dest/'issue.md').write_text(s,encoding='utf-8')
    print(dest,len(s))
