import csv
import json
import re
import unittest
from experiments.exp46_polish_checks import replay, loops, check440

class TestPolish(unittest.TestCase):
    def test_alignment(self):
        rows,counts=replay.replay()
        self.assertEqual((len(rows),len(counts),sum(counts.values())),(64,47,770))
        self.assertEqual(sum(v for q,v in counts.items() if replay.M[q]=='-'),250)
        strip=lambda s:re.sub(r'\{[^}]+\}|\(\d\)|[^0-9]','',s)
        self.assertEqual(''.join(strip(row[2]) for row in rows),''.join(strip(row[3]) for row in rows))
        with (replay.HERE/'replay.tsv').open(encoding='utf-8') as f:
            self.assertEqual([list(t) for t in rows],list(csv.reader(f,delimiter='\t'))[1:])

    def test_reading(self):
        rows,_=replay.replay()
        text=''.join(row[-1] for row in rows)
        for word in ['krolpiiewodywsansusy','list sobie'.replace(' ',''),'wpotsdamie',
                     'graffadefinkenstein','audye?ncyi','niewiemcosiezyska']:
            self.assertIn(word,text)
        self.assertEqual(text.count('?')-sum(t.count('?') for t in re.findall(r'\{[^}]*\}',text)),3)

    def test_controls(self):
        r=json.loads((replay.HERE/'runs.json').read_text(encoding='utf-8'))
        for reward in ['3.15','3.8']:
            self.assertEqual(r['control_'+reward]['best']['hits'],773)
            self.assertGreater(r['real_'+reward]['best']['score'],r['shuffle_'+reward]['best']['score'])
        k={t:v if v!='-' else '' for t,v in replay.M.items()}
        for run,expected in [('real_3.15',37),('partition',29)]:
            self.assertEqual(sum(k.get(t)==c for t,c in r[run]['best']['key'].items()),expected)

    def test_loops(self):
        signs,words=loops.audit()
        self.assertEqual(len(signs),40)
        self.assertEqual(len(words),38)
        self.assertEqual(sum(r[-1]=='b' for r in signs),15)
        self.assertIn('brabant',[r[-1] for r in words])

    def test_440(self):
        with (replay.HERE/'initial440.tsv').open(encoding='utf-8') as f:
            ts=[q for row in csv.DictReader(f,delimiter='\t') for q in row['tokens'].split() if q!='/']
        self.assertEqual((len(ts),len(set(ts)),sum(q in check440.K for q in ts)),(94,62,10))
