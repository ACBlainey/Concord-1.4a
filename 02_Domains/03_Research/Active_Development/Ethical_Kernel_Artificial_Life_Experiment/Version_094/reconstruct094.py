"""Reassemble exact raw NPZ files from verified archival parts without silently overwriting."""
import csv,hashlib,pathlib
for r in csv.DictReader(open('raw_originals.csv')):
    p=pathlib.Path(r['path'])
    b=b''.join(pathlib.Path(p.name+f'.part{i:02d}').read_bytes() for i in range(int(r['parts'])))
    assert len(b)==int(r['byte_count']) and hashlib.sha256(b).hexdigest()==r['sha256'],p
    if p.exists():assert p.read_bytes()==b,f'Existing file differs: {p}'
    else:p.write_bytes(b)
    print(p,'verified',len(b))
