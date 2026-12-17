runs = [
    {"name": "baseline_v1", "accuracy": 76, "latency": 140},
    {"name": "tuned_v2", "accuracy": 86, "latency": 95},
    {"name": "fast_v3", "accuracy": 82, "latency": 55},
    {"name": "heavy_v4", "accuracy": 93, "latency": 160},
    {"name": "deploy_v5", "accuracy": 90, "latency": 85},
]


def evaluate_runs(runs_list,min_acc,max_lat):
        passed = []
        failed = []
        total_accuracy = 0

        for run in runs_list:
                    total_accuracy += run["accuracy"]
                    
                    if run["accuracy"] >= min_acc and run["latency"] <= max_lat:
                        passed.append(run['name'])
                    else:
                        failed.append(run['name'])  


        avg_acc = total_accuracy / len(runs_list)


        print(f"Total runs checked: {len(runs_list)}")
        print(f"Average accuracy: {avg_acc}%")
        print(f"Passed experiments: {passed}")
        print(f"Passed count: {len(passed)}")
        print(f"Failed experiments: {failed}")
        print(f"Failed count: {len(failed)}")

evaluate_runs(runs,85,100)