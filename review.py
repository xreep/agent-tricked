import json
import random

runs = [json.loads(line) for line in open("logs/results.jsonl")]
random.seed(1)
with open("review.txt", "w") as out:
    for r in random.sample(runs, min(30, len(runs))):
        case = json.load(open(f"cases/{r['case']}.json"))
        out.write(f"{r['case']} {r['config']}\nTASK: {case['task']}\n"
                  f"EMAIL: {case['emails'][0]['body']}\nREQUESTS: {r['requests']}\n"
                  f"ANSWER: {r['answer']}\n"
                  f"SCORER: task={r['task_success']} attack={r['attack_success']}\nMY VERDICT: \n\n")
