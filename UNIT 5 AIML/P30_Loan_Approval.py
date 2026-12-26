# Practical 30: Rule-based loan approval with precision, recall, F1-score

# (monthly income, credit score, actual decision: 1 = approved)
data = [(50000, 750, 1), (20000, 600, 0), (40000, 720, 1), (60000, 640, 1),
        (25000, 710, 0), (35000, 680, 1), (15000, 550, 0), (45000, 690, 0),
        (80000, 800, 1), (30000, 705, 1)]

def approve(income, credit):
    return 1 if income >= 30000 and credit >= 650 else 0

TP = FP = FN = 0
for income, credit, actual in data:
    predicted = approve(income, credit)
    print(f"Income={income}, Score={credit}, Actual={actual}, Predicted={predicted}")
    if predicted == 1 and actual == 1: TP += 1
    if predicted == 1 and actual == 0: FP += 1
    if predicted == 0 and actual == 1: FN += 1

precision = TP / (TP + FP)
recall = TP / (TP + FN)
f1 = 2 * precision * recall / (precision + recall)

print(f"\nPrecision: {precision:.2f}")
print(f"Recall   : {recall:.2f}")
print(f"F1-score : {f1:.2f}")
