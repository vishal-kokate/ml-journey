import csv

class ExperimentRun:
    def __init__(self,name,accuracy,latency_ms):
        self.name = name
        self.accuracy = accuracy
        self.latency_ms = latency_ms

    def passes(self,min_accuracy = 0.85,max_latency = 100):
        return self.accuracy >= min_accuracy and self.latency_ms <= max_latency   

    def __repr__(self):
        return f"ExperimentRun(name='{self.name}', acc={self.accuracy}, latency={self.latency_ms}ms)" 
    
def load_runs_as_objects(filepath):
    runs = []
    with open(filepath,'r',newline="") as file :
        reader = csv.DictReader(file)
        for row in reader :
            run = ExperimentRun(
                name = row["name"],
                accuracy=float(row['accuracy']),
                latency_ms=int(row["latency_ms"]),
            )
            runs.append(run)
    return runs


runs = load_runs_as_objects('runs.csv')
passing_runs = [run for run in runs if run.passes()]

print(f"Loaded {len(runs)} runs from CSV.")
print("Passing Runs :")

for run in passing_runs:
    print(run)