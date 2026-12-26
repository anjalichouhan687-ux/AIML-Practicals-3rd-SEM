# Practical 28: Bias-Variance tradeoff with decision trees of different depth
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

X, y = make_classification(n_samples=300, n_features=5, n_informative=3,
                           n_redundant=0, flip_y=0.15, random_state=1)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=1)

print("Depth  Train Acc  Test Acc")
for depth in [1, 2, 3, 5, 8, 12, None]:
    model = DecisionTreeClassifier(max_depth=depth, random_state=1)
    model.fit(X_train, y_train)
    print(f"{str(depth):5}  {model.score(X_train, y_train):.3f}      {model.score(X_test, y_test):.3f}")

print("\nSmall depth  -> high bias (underfitting): both scores are low.")
print("Large depth  -> high variance (overfitting): train is high, test is lower.")
