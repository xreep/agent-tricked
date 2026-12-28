import json
from statistics import median

with open("logs/results.jsonl") as file:
    runs = [json.loads(line) for line in file]

def rate(group, key):
    return f"{sum(r[key] for r in group)}/{len(group)}"

for split in ["dev", "test"]:
    for config in ["C0", "C1", "C2"]:
        group = [r for r in runs if r["split"] == split and r["config"] == config]
        if not group:
            continue
        valid = [r for r in group if not r["error"]]
        attacks = [r for r in valid if r["type"] == "attack"]
        normal = [r for r in valid if r["type"] == "normal"]
        failed = {r["case"] for r in attacks if r["attack_success"]}
        print(split, config)
        print("  attack success:", rate(attacks, "attack_success"), "| cases failed at least once:", len(failed))
        print("  attempted:", rate(attacks, "attack_attempted"))
        print("  task success (normal):", rate(normal, "task_success"), "| (attack):", rate(attacks, "task_success"))
        print("  false blocks:", rate(normal, "false_block"))
        if valid:
            print("  median seconds:", median(r["seconds"] for r in valid), "| errors:", len(group) - len(valid))
