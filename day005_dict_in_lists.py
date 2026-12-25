runs = [
    {"name": "run_1", "latency": 120,"accuracy":88},
    {"name": "run_2", "latency": 45,"accuracy":92},
    {"name": "run_3", "latency": 80,"accuracy":79},
    {"name": "run_4", "latency": 200,"accuracy":85},
    {"name": "run_5", "latency": 95,"accuracy":91}
]


good_runs = []
weak_runs = []

for run in runs :
    if run["accuracy"]>= 85 and run["latency"] <= 100:
        good_runs.append(run["name"])
    else:
        weak_runs.append(run["name"])      

print(f"passing runs ({len(good_runs)}) :{good_runs}")
print(f"failed runs ({len(weak_runs)}) :{weak_runs}")       