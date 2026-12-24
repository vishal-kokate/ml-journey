model_name = "Baseline_Classifier"
accuracies = [0.72,0.78,0.81,0.79,0.85]

print(f"tracking experiement for :{model_name}")

best_accuracy = 0.0
for run_number,acc in enumerate(accuracies,start = 1):
    print(f"Run {run_number} : Accuracy = {acc * 100:.1f}%")
    if acc > best_accuracy:
        best_accuracy = acc

print(f"\nBest Accuracy Achieved : {best_accuracy * 100:.1f}%")  