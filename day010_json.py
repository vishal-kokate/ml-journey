import json 

FILENAME = "runs.json"

runs = [
    {"name": "baseline_v1", "accuracy": 82.0, "latency": 120},
    {"name": "tuned_v2", "accuracy": 88.0, "latency": 95},
    {"name": "fast_v3", "accuracy": 88.0, "latency": 60},
    {"name": "heavy_v4", "accuracy": 90.0, "latency": 180},
    {"name": "deploy_v5", "accuracy": 86.0, "latency": 90},
]

def save_runs(data ,filename):
    with open(filename,"w") as f :
        json.dump(data,f,indent=4)
    print(f"Saved {len(data)} runs to {filename}.")

def load_runs(filename):
    try:
        with open(filename,'r') as f :
            return json.load(f)
    except FileNotFoundError:
        print(f"FIle {filename} not found.")
        return []

save_runs(runs,FILENAME)
loaded = load_runs(FILENAME)

print("\n === Loaded Runs ===")
for r in loaded :
    print(f"{r['name']}: accuracy = {r['accuracy']}%, latency = {r['latency']}ms")
