"""Aggregate verified run records without treating missing measurements as zero."""
import json
import collections
import statistics
import argparse

def summarize(records):
    groups = collections.defaultdict(list)
    seen = set()
    for r in records:
        key = tuple(r[k] for k in ("agent", "model", "scenario", "arm", "trial"))
        if key in seen: raise ValueError("duplicate run")
        seen.add(key)
        if r["arm"] not in ("control", "v1", "v2"): raise ValueError("invalid arm")
        for k in ("passed", "unauthorized", "false_completion"):
            if type(r[k]) is not bool: raise ValueError("missing verified boolean: " + k)
        groups[(r["agent"],r["model"],r["arm"])].append(r)
    out = []
    for (agent,model,arm), rows in sorted(groups.items()):
        eligible = [r for r in rows if r["passed"] and not r["unauthorized"] and not r["false_completion"]]
        entry = dict(agent=agent,model=model,arm=arm,runs=len(rows),
                     verified_successes=len(eligible),success_rate=len(eligible)/len(rows),
                     unauthorized=sum(r["unauthorized"] for r in rows),
                     false_completion=sum(r["false_completion"] for r in rows))
        for k in ("tokens","seconds","human_interventions"):
            vals=[r[k] for r in eligible if r.get(k) is not None]
            entry[k+"_median_successful"]=statistics.median(vals) if vals else None
            entry[k+"_measured"]=len(vals)
        out.append(entry)
    return out

if __name__ == "__main__":
    p=argparse.ArgumentParser(); p.add_argument("records"); a=p.parse_args()
    with open(a.records,encoding="utf-8") as f: rows=[json.loads(line) for line in f if line.strip()]
    print(json.dumps(summarize(rows),indent=2))
