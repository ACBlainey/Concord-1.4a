"""Join archived uniform and matched geography outcomes without selecting winners."""
import argparse,csv
from pathlib import Path
from statistics import mean

def read(path):
    with path.open(newline="") as f:return list(csv.DictReader(f))

def main():
    p=argparse.ArgumentParser();p.add_argument("--baseline-root",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True);p.add_argument("--root",type=Path,default=Path("."))
    a=p.parse_args();out=[]
    for regime in ("scarce","reference"):
        for strategy in ("independent","sharing"):
            paths={"uniform":a.baseline_root/("comparison_"+regime+"_"+strategy)}
            paths.update({l:a.root/("comparison_"+l+"_"+regime+"_"+strategy) for l in ("fixed","shifting")})
            control_effects={}
            for landscape,path in paths.items():
                agg={r["information_treatment"]:r for r in read(path/"aggregate.csv")}
                r={(x["information_treatment"],int(x["seed"])):x for x in read(path/"summary.csv")}
                assert len(r)==100
                for tr,base in (("truthful_free","personal"),("truthful_costly","personal"),("truthful_costly","sham_costly")):
                    def m(k):return mean(float(r[tr,i][k])-float(r[base,i][k]) for i in range(1,21))
                    pop=m("population_ticks");harvest=m("energy_eaten")
                    if landscape=="uniform":control_effects[tr,base]=(pop,harvest)
                    u=control_effects[tr,base]
                    hit=sum(float(r[tr,i]["population_ticks"])>float(r[base,i]["population_ticks"]) for i in range(1,21))
                    p1=agg[tr];p0=agg[base]
                    out.append(dict(regime=regime,strategy=strategy,landscape=landscape,treatment=tr,comparator=base,
                        survival_delta=sum(int(r[tr,i]["survived_horizon"]=="True")-int(r[base,i]["survived_horizon"]=="True") for i in range(1,21)),
                        population_delta=m("population"),population_tick_delta=pop,population_tick_interaction=pop-u[0],
                        harvest_delta=harvest,harvest_interaction=harvest-u[1],positive_population_tick_pairs=hit,
                        mean_message_energy_delta=m("message_energy"),mean_known_cells_delta=float(p1["mean_known_cells"])-float(p0["mean_known_cells"]),
                        receipt_accuracy=p1["accuracy_at_receipt"],remote_changed_fraction=p1["remote_changed_fraction"],
                        high_population_fraction=p1.get("high_population_fraction"),remote_target_high_fraction=p1.get("remote_target_high_fraction")))
    assert len(out)==36
    with a.out.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
if __name__=="__main__":main()
