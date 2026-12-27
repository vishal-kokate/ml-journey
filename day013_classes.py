class ExperimentRun:
    def __init__(self,name,accuracy,latency_ms):
        self.name = name
        self.accuracy = accuracy
        self.latency_ms = latency_ms

    def passes(self,min_accuracy = 0.85,max_latency = 100):
        return self.accuracy >= min_accuracy and self.latency_ms <= max_latency   

    def __repr__(self):
        return f"ExperimentRun(name='{self.name}', acc={self.accuracy}, latency={self.latency_ms}ms)" 
    

runs = [
        ExperimentRun("baseline_v1", 0.81, 120),
        ExperimentRun("tuned_v2", 0.89, 85),
        ExperimentRun("fast_v3", 0.83, 60),
        ExperimentRun("heavy_v4", 0.91, 140),
        ExperimentRun("deploy_v5", 0.88, 95),
    ]

passing_runs = [run for run in runs if run.passes()]

print("Passing Runs : ")
for run in passing_runs:
    print(run)
