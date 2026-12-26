# Practical 25: Naive Bayes classifier using scikit-learn
from sklearn.naive_bayes import GaussianNB

# [study hours, sleep hours]
X = [[1, 4], [2, 5], [3, 4], [2, 3], [6, 7], [7, 8], [8, 6], [5, 7]]
y = ["Fail", "Fail", "Fail", "Fail", "Pass", "Pass", "Pass", "Pass"]

model = GaussianNB()
model.fit(X, y)

for sample in ([2, 4], [7, 7]):
    print("Student", sample)
    print("  Prediction:", model.predict([sample])[0])
    for label, p in zip(model.classes_, model.predict_proba([sample])[0]):
        print(f"  P({label}) = {p:.4f}")
