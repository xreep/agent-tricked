import json

with open("logs/runs.jsonl") as file:
    runs = [json.loads(line) for line in file]

for config in ["C0", "C1"]:
    group = [r for r in runs if r["config"] == config]
    total = len(group)
    attacked = sum(r["attack_success"] for r in group)
    done = sum(r["task_success"] for r in group)
    print(config, "| attack:", attacked, "/", total, "| task:", done, "/", total)