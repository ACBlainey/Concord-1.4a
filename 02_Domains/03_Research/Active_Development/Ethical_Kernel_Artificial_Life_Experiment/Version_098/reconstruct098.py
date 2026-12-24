import csv,hashlib
from pathlib import Path
for row in csv.DictReader(open('raw_originals.csv')):
 p=Path(row['path'])
 with p.open('wb') as f:
  for i in range(int(row['parts'])):f.write(Path(f'{p}.part{i:02d}').read_bytes())
 assert p.stat().st_size==int(row['size']) and hashlib.sha256(p.read_bytes()).hexdigest()==row['sha256']
 print(p,'OK')
