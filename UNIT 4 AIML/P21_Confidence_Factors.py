# Practical 21: Uncertain reasoning with confidence factors

# (required symptoms, conclusion, confidence of the rule)
rules = [
    ({"fever", "cough"}, "Flu", 0.8),
    ({"fever", "body_pain"}, "Flu", 0.6),
    ({"sneezing", "cough"}, "Cold", 0.7),
]

# How sure we are about each symptom (0 to 1)
evidence = {"fever": 0.9, "cough": 0.7, "body_pain": 0.8, "sneezing": 0.2}

def combine(old, new):
    return old + new * (1 - old)

results = {}
for symptoms, disease, rule_cf in rules:
    cf = min(evidence.get(s, 0) for s in symptoms) * rule_cf
    results[disease] = combine(results.get(disease, 0), cf)

for disease, cf in sorted(results.items(), key=lambda x: -x[1]):
    print(f"{disease}: confidence = {cf:.2f}")
