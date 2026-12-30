import numpy as np

accuracies = np.array([0.82,0.88,0.79,0.91,0.85])
latency_ms = np.array([120,95,60,140,80])

print("Accuracies Into (%): ", accuracies * 100)

print("Shape of Accuracies : ", accuracies.shape)
print("Mean of Accuracies : ", accuracies.mean())

print("Shape of Latency_ms :", latency_ms.shape)
print("Mean of Latency_ms :", latency_ms.mean())

mask =( accuracies >= 0.85) & (latency_ms <= 100)

print("Passing mask : ",mask)
print("Passing accuracies :",accuracies[mask])
print("Passing latency_ms :",latency_ms[mask])