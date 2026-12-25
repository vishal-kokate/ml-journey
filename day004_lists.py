latencies = [120, 45, 200, 80, 95, 150]  

fast_runs = []
slow_runs = []

for latency in latencies:
    if latency <= 100:
        fast_runs.append(latency)
    else:
        slow_runs.append(latency)

print(fast_runs)
print(slow_runs)   

print(f"There were {len(fast_runs)} fast runs!")