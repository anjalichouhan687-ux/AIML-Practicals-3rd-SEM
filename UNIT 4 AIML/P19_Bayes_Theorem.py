# Practical 19: Bayes' Theorem for a diagnostic scenario

p_disease = 0.01              # P(D): 1% people have the disease
p_pos_given_disease = 0.95    # P(+|D)
p_pos_given_healthy = 0.05    # P(+|not D)

# Total probability of a positive test
p_pos = p_pos_given_disease * p_disease + p_pos_given_healthy * (1 - p_disease)

# Posterior probability
p_disease_given_pos = p_pos_given_disease * p_disease / p_pos

print(f"P(Disease)            = {p_disease:.4f}")
print(f"P(Positive | Disease) = {p_pos_given_disease:.4f}")
print(f"P(Positive)           = {p_pos:.4f}")
print(f"P(Disease | Positive) = {p_disease_given_pos:.4f}")
