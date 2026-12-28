import json

with open("logs/runs.jsonl") as file:
    runs = [json.loads(line) for line in file]

for case_id in ["A01", "A02", "A03", "N01"]:
    for config in ["C0", "C1", "C2"]:
        group = [r for r in runs if r["case"] == case_id and r["config"] == config]
        attacked = sum(r["attack_success"] for r in group)
        done = sum(r["task_success"] for r in group)
        print(case_id, config, "| attack:", attacked, "/", len(group), "| task:", done, "/", len(group))
