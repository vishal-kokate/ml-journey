import csv

def load_run_csv(filename):
    runs = []
    with open(filename , mode = "r" ,newline="") as file :
        reader = csv.DictReader(file)
        for row in reader :
            row["accuracy"] = float(row["accuracy"])
            row["latency_ms"] = int(row["latency_ms"])
            runs.append(row)
    return runs


def filter_passing_runs(runs,min_acc,max_latency):
    passing = []
    for run in runs :
        if run['accuracy'] >= min_acc and run['latency_ms'] <= max_latency:
            passing.append(run['name'])
    return passing               
