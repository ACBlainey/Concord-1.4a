"""Exact replays using frozen original V001 source; verify every original summary field."""
import csv, json, sys, unittest
import original001 as old
sys.modules['model']=old
import original_test
assert unittest.TextTestRunner(verbosity=1).run(unittest.defaultTestLoader.loadTestsFromModule(original_test)).wasSuccessful()
manifest=json.load(open('original_saved_manifest.json'))
c=old.Config(**manifest['config'])
saved=list(csv.DictReader(open('original_saved_summary.csv')))
with open('original_replayed_summary.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(saved[0]));w.writeheader()
    for record,seed in zip(saved,manifest['seeds']):
        v=old.simulate(c,seed,manifest['steps'],manifest['sample_every'],verify=True)
        row=dict(seed=seed,peak_population=v['peak_population'],extinction_tick=v['extinction_tick'],survived_horizon=v['survived_horizon'],**v['history'][-1])
        for key,value in row.items():
            assert ('' if value is None else str(value))==record[key],(seed,key,value,record[key])
        w.writerow(row)
print('30 exact original V001 summaries reproduced',flush=True)
