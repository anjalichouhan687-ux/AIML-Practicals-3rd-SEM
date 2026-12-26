# Practical 22: Weather prediction using Naive Bayes reasoning

# (humidity, temperature, weather)
data = [
    ("high", "low", "Rain"), ("high", "medium", "Rain"), ("high", "low", "Rain"),
    ("high", "high", "Rain"), ("low", "high", "Sunny"), ("low", "medium", "Sunny"),
    ("low", "high", "Sunny"), ("high", "high", "Sunny"), ("low", "low", "Sunny"),
    ("high", "medium", "Rain"),
]

def predict(humidity, temperature):
    scores = {}
    for label in ("Rain", "Sunny"):
        rows = [r for r in data if r[2] == label]
        p = len(rows) / len(data)
        # +1 and +2 / +3 avoid zero probability (Laplace smoothing)
        p *= (sum(r[0] == humidity for r in rows) + 1) / (len(rows) + 2)
        p *= (sum(r[1] == temperature for r in rows) + 1) / (len(rows) + 3)
        scores[label] = p
    total = sum(scores.values())
    return {k: v / total for k, v in scores.items()}

humidity = input("Humidity (high/low): ").strip().lower()
temperature = input("Temperature (high/medium/low): ").strip().lower()

probs = predict(humidity, temperature)
for label, p in probs.items():
    print(f"P({label}) = {p:.2f}")
print("Predicted weather:", max(probs, key=probs.get))
