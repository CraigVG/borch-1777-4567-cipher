#!/usr/bin/env python3
"""Replay the full five-line French passage against the sibling-attested key."""
import csv,json,sys
from pathlib import Path
from decode import load_tx,decode_and_count
ROOT=Path(__file__).resolve().parents[1]
plan=[item for line in (ROOT/'word_plan.txt').read_text().splitlines() if line.strip() and not line.startswith('#') for item in line.split()]
key=json.loads((ROOT/'key.json').read_text())['key']
raw,_,count,rows=decode_and_count(load_tx(ROOT/'transcription.txt'),key,plan)
assert (count['sure'],count['cipher_words'])==(15,24),count
if '--write' in sys.argv:
    (ROOT/'decryption.txt').write_text(raw)
    (ROOT/'count.json').write_text(json.dumps(count,indent=2)+'\n')
    with (ROOT/'words.tsv').open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
else:
    assert raw==(ROOT/'decryption.txt').read_text()
    assert json.loads((ROOT/'count.json').read_text())==count
    with (ROOT/'words.tsv').open(encoding='utf-8') as f:
        assert list(csv.DictReader(f,delimiter='\t'))==[{k:str(v) for k,v in r.items()} for r in rows]
print('4567: 15/24 (62.5%), read in part')
