runs = [
    {"name": "baseline_v1", "accuracy": 82.0, "latency": 120},
    {"name": "tuned_v2", "accuracy": 89.5, "latency": 95},
    {"name": "fast_v3", "accuracy": 81.0, "latency": 45},
    {"name": "heavy_v4", "accuracy": 90.0, "latency": 150},
    {"name": "deploy_v5", "accuracy": 86.5, "latency": 80},
]


by_accuracy = sorted(runs, key = lambda run:run['accuracy'],reverse=True)
by_latency = sorted(runs, key = lambda run:run['latency'])

print("=== Ranked by Accuracy (Highest First) ===")
for run in by_accuracy:
    print(f"{run['name']}:{run['accuracy']}% ({run['latency']}ms) ")

print(" === Ranked by Latency(Fastest First) ===")

for run in by_latency:
    print(f"{run['name']}:{run['latency']}ms ({run['accuracy']}%)")