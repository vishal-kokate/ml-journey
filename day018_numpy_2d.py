import numpy as np

runs = np.array([
    [0.82, 120],
    [0.88, 95],
    [0.79, 85],
    [0.91, 140],
    [0.85, 80],
])

print(f"Dataset shape : {runs.shape[0]} runs, {runs.shape[1]} metrics")

col_means = runs.mean(axis = 0)
print(f"Average Accuracies : {col_means[0]:.3f}")
print(f"Average Accuracies : {col_means[1]:.2f}")

accuracies = runs[:,0]
latencies = runs[:,1]

passing_masks = (accuracies >= .85) & (latencies <=100)

passing_runs = runs[passing_masks]
print("\nPassing runs (accuracy >= 0.85 & latency <= 100):")
print(passing_runs)
print(f"Passing_counts : {passing_runs.shape[0]}")

flat_runs = runs.reshape(-1)
print("\nFlattened :",flat_runs)
print("Restored Shape :",flat_runs.reshape(5,2).shape)