"""Run reproducible baseline experiments or generate an offline replay."""
import argparse
import csv
import json
from pathlib import Path
from model import Config, simulate, VERSION


def csv_write(path, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode", choices=["run", "batch", "replay"])
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--runs", type=int, default=20, help="batch only, consecutive seeds")
    p.add_argument("--steps", type=int, default=500)
    p.add_argument("--sample-every", type=int, default=1)
    p.add_argument("--out", type=Path, required=True, help="new output directory")
    p.add_argument("--strategy", choices=["independent","sharing","mixed"], help="override config strategy")
    p.add_argument("--config", type=Path, help="JSON file containing Config overrides")
    p.add_argument("--verify", action="store_true", help="check conservation after every tick")
    a = p.parse_args()
    if a.steps < 0 or a.sample_every < 1 or a.runs < 1:
        p.error("steps >= 0, sample-every and runs >= 1")
    try:
        cfg = json.loads(a.config.read_text()) if a.config else {}
        if a.strategy is not None: cfg["strategy"] = a.strategy
        c = Config(**cfg)
    except (ValueError, TypeError, OSError) as e:
        p.error(str(e))
    a.out.mkdir(parents=True, exist_ok=False)
    summaries, series = [], []
    for seed in range(a.seed, a.seed + (a.runs if a.mode == "batch" else 1)):
        result = simulate(c, seed, a.steps, a.sample_every, a.mode == "replay", a.verify)
        summaries.append(dict(seed=seed, peak_population=result["peak_population"],
                              extinction_tick=result["extinction_tick"],
                              survived_horizon=result["survived_horizon"],
                              **result["history"][-1]))
        series.extend(dict(seed=seed, **row) for row in result["history"])
        if a.mode == "replay":
            template = Path(__file__).with_name("replay_template.html").read_text(encoding="utf-8")
            (a.out/"replay.html").write_text(template.replace("/*__DATA__*/null",
                json.dumps(result, separators=(",", ":"))), encoding="utf-8")
    csv_write(a.out/"summary.csv", summaries)
    csv_write(a.out/"timeseries.csv", series)
    (a.out/"manifest.json").write_text(json.dumps(dict(model_version=VERSION, mode=a.mode,
        seeds=[s["seed"] for s in summaries], config=result["config"], steps=a.steps,
        sample_every=a.sample_every, verified_each_tick=a.verify), indent=2)+"\n", encoding="utf-8")
    print(f"{len(summaries)} run(s); {sum(s['survived_horizon'] for s in summaries)} survived "
          f"through tick {a.steps}; output: {a.out}")


if __name__ == "__main__":
    main()
