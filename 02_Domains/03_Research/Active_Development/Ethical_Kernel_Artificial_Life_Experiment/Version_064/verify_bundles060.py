"""Check bundled records, using manifest and local original files when available."""
import hashlib, json, tarfile, gzip, csv, io
from pathlib import Path
from compare060 import LEVELS,POLICIES
from itertools import product
names={"episodes.csv.gz","facilities.csv.gz","founders.csv.gz","lifetimes.csv.gz","population_trajectories.csv.gz","renewal_trajectories.csv.gz","timeseries.csv.gz","windows.csv.gz","phase_trajectories.csv.gz"}
def main():
    count=0
    for s,l,p in product(("fine","broad"),LEVELS,POLICIES):
        folder=Path(f"comparison_{s}_{l:03}_{p}")
        with tarfile.open(folder/"trajectories.tar.gz","r:gz") as t:
            assert {x.name for x in t.getmembers()}==names and all(x.isfile() for x in t.getmembers())
            for name in sorted(names):
                with t.extractfile(name) as f: data=f.read()
                if (folder/name).exists():
                    assert (folder/name).read_bytes()==data,(folder,name)
                decoded=gzip.decompress(data)
                assert decoded and b"\n" in decoded
                print(folder,name,hashlib.sha256(data).hexdigest())
                count+=1
        m=json.loads((folder/"manifest.json").read_text())
        with (folder/"summary.csv").open() as f: assert len(list(csv.DictReader(f)))==m["runs"]
    print(f"Verified {count} bundled files in 36 configurations.")
if __name__=="__main__":main()
