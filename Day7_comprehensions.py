runs = [
    {"name": "baseline_v1", "accuracy": 82.0, "latency": 120},
    {"name": "tuned_v2", "accuracy": 87.5, "latency": 95},
    {"name": "fast_v3", "accuracy": 81.0, "latency": 70},
    {"name": "heavy_v4", "accuracy": 90.0, "latency": 150},
    {"name": "deploy_v5", "accuracy": 86.5, "latency": 90},
]

# To extract all accuracies
accuracies= [run["name"] for run in runs]
print(accuracies)

# To filter high accuraies names
high_acc_name = [run['name'] for run in runs if run['accuracy'] >= 85]
print(high_acc_name)

passed_runs = [
    run['name'] for run in runs if run['accuracy'] >= 85 and run['latency'] <= 100
]
print(passed_runs)


failed_runs_upper = [
    run['name'].upper()
    for run in runs 
    if run['accuracy'] < 85 or run['latency'] > 100 
    ]
print(failed_runs_upper)