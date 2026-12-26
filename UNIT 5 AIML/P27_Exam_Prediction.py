# Practical 27: Exam performance prediction
from sklearn.tree import DecisionTreeClassifier

# [attendance %, internal marks out of 30]
X = [[90, 27], [85, 24], [75, 20], [80, 18], [60, 12], [50, 15], [40, 8], [65, 9]]
y = ["Pass", "Pass", "Pass", "Pass", "Fail", "Fail", "Fail", "Fail"]

model = DecisionTreeClassifier(random_state=0)
model.fit(X, y)

attendance = float(input("Enter attendance %: "))
internal = float(input("Enter internal marks (out of 30): "))
print("Predicted result:", model.predict([[attendance, internal]])[0])
