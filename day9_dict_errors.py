runs = [
    {"name": "baseline_v1", "accuracy": 82.0, "latency": 120},
    {"name": "tuned_v2", "accuracy": 88.0, "latency": 95},
    {"name": "fast_v3", "accuracy": 88.0, "latency": 60},
    {"name": "heavy_v4", "accuracy": 90.0, "latency": 180},
    {"name": "deploy_v5", "accuracy": 86.0, "latency": 90},
]

accuracy_map = {r["name"]:r["accuracy"] for r in runs}
latency_map = {r['name']:r["latency"] for r in runs}

def get_metrics(name,lookup,label):
    try:
        return f"{name} {label} : {lookup[name]}"
    except KeyError:
        return f"Run {name} not found !"
    

print("=== Accuracy Lookup ===")
print(get_metrics("tuned_v2",accuracy_map,"Accuracy"))
print(get_metrics("deploy_v5",accuracy_map,"Accuracy")) 

print("=== Latency Lookup ===")
print(get_metrics("fast_v3",latency_map,"Latency"))
print(get_metrics("ghost_v9",latency_map,"Latency"))