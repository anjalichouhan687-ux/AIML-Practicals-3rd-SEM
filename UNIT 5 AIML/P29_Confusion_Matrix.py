# Practical 29: Accuracy using a confusion matrix (1 = positive, 0 = negative)

actual    = [1, 0, 1, 1, 0, 0, 1, 0, 1, 0]
predicted = [1, 0, 1, 0, 0, 1, 1, 0, 1, 0]

pairs = list(zip(actual, predicted))
TP = pairs.count((1, 1))
TN = pairs.count((0, 0))
FP = pairs.count((0, 1))
FN = pairs.count((1, 0))

print("True Positive :", TP)
print("True Negative :", TN)
print("False Positive:", FP)
print("False Negative:", FN)
print(f"Accuracy: {(TP + TN) / len(pairs) * 100:.2f}%")
