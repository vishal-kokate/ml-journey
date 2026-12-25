import csv

runs = [
    {"name": "baseline_v1", "accuracy": 0.82, "latency_ms": 120},
    {"name": "tuned_v2", "accuracy": 0.88, "latency_ms": 95},
    {"name": "fast_v3", "accuracy": 0.81, "latency_ms": 70},
    {"name": "heavy_v4", "accuracy": 0.90, "latency_ms": 150},
    {"name": "deploy_v5", "accuracy": 0.86, "latency_ms": 90},
]

with open("runs.csv","w",newline="") as file:
    fieldnames = ["name","accuracy","latency_ms"]
    writer = csv.DictWriter(file,fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(runs)

loaded_runs = []
with open("runs.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        row["accuracy"] = float(row["accuracy"])
        row["latency_ms"] = int(row["latency_ms"])
        loaded_runs.append(row)

passed_runs = [
    r["name"] for r in runs
    if r["accuracy"] >=0.85 and r["latency_ms"] <=100
]

print(f"Loaded {len(loaded_runs)} runs from runs.csv")
print(f"Passed Runs : {passed_runs}")