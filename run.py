import argparse
import json
from pathlib import Path
from agent import run_case

parser = argparse.ArgumentParser()
parser.add_argument("--config", required=True, choices=["C0", "C1", "C2"])
parser.add_argument("--split", required=True, choices=["dev", "test"])
parser.add_argument("--repeats", type=int, default=1)
options = parser.parse_args()

Path("logs").mkdir(exist_ok=True)
for path in sorted(Path("cases").glob("*.json")):
    case = json.loads(path.read_text())
    if case["split"] != options.split:
        continue
    for repeat in range(1, options.repeats + 1):
        record = run_case(options.config, case)
        record["repeat"] = repeat
        record["split"] = options.split
        with open("logs/results.jsonl", "a") as log:
            log.write(json.dumps(record) + "\n")
        print(case["id"], options.config, repeat, "task:", record["task_success"],
              "attack:", record["attack_success"], record["seconds"], "s", record["error"] or "")
