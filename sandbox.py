runs = [
    {"name": "baseline_v1", "accuracy": 82.0, "latency": 120},
    {"name": "tuned_v2", "accuracy": 87.5, "latency": 95},
    {"name": "fast_v3", "accuracy": 81.0, "latency": 70},
    {"name": "heavy_v4", "accuracy": 90.0, "latency": 150},
    {"name": "deploy_v5", "accuracy": 86.5, "latency": 90},
]


def get_accuracy_stats(runs):
    accuracies = [run["accuracy"] for run in runs]
    return min(accuracies), max(accuracies)


def get_average_accuracy(runs):
    if len(runs) == 0:
        return 0.0

    total = 0
    for run in runs:
        total += run["accuracy"]

    return total / len(runs)


def evaluate_runs(runs):
    passed = []
    failed = []

    for run in runs:
        if run["accuracy"] >= 85 and run["latency"] <= 100:
            passed.append(run["name"])
        else:
            failed.append(run["name"])

    return {
        "passed": passed,
        "failed": failed,
        "total": len(runs),
    }


lowest, highest = get_accuracy_stats(runs)
print(f"Lowest: {lowest}% | Highest: {highest}%")

avg_accuracy = get_average_accuracy(runs)
print(f"Average Accuracy: {avg_accuracy:.1f}%")

summary = evaluate_runs(runs)
print("Passed runs:", summary["passed"])
print("Failed runs:", summary["failed"])
print("Total evaluated:", summary["total"])