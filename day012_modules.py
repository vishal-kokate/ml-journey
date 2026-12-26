
from ml_utils import filter_passing_runs ,load_run_csv
runs = load_run_csv("runs.csv")
passed = filter_passing_runs(runs,0.85,100)

print("Loaded_runs :",len(runs))
print("Passed_runs :",passed)

