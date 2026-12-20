"""Post-trial descriptive check for identical actual population trajectories across calendars."""
from pathlib import Path
from compare import read,write,ARMS,SEEDS
def main():
    out=[]
    for p in sorted(Path(".").glob("comparison_*/population_trajectories.csv.gz")):
        rows=read(p);idx={(r["arm"],int(r["seed"]),r["breeding"]):r for r in rows}
        assert len(idx)==160
        scale,rot=p.parent.name.split("_")[1:]
        for arm in ARMS:
            for seed in SEEDS:
                a,b=idx[arm,seed,"0"],idx[arm,seed,"1"]
                first=next((t for t in range(401) if a[str(t)]!=b[str(t)]),None)
                out.append(dict(scale=scale,rotation=rot,arm=arm,seed=seed,seed_set=a["seed_set"],full_population_trajectory_match=int(first is None),first_difference_tick=first))
    assert len(out)==320
    write(Path("calendar_trajectory_checks.csv"),out)
    for rot in ("none","expiry"):
        print(rot,sum(x["full_population_trajectory_match"] for x in out if x["rotation"]==rot),"/160")
if __name__=="__main__":main()
