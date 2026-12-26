# Practical 20: Bayesian Network - Burglary Alarm problem
# Burglary -> Alarm <- Earthquake ;  Alarm -> JohnCalls, MaryCalls
from itertools import product

P_B = 0.001
P_E = 0.002
P_A = {(True, True): 0.95, (True, False): 0.94,
       (False, True): 0.29, (False, False): 0.001}
P_J = {True: 0.90, False: 0.05}
P_M = {True: 0.70, False: 0.01}

def pr(p, value):
    return p if value else 1 - p

def joint(b, e, a, j, m):
    return (pr(P_B, b) * pr(P_E, e) * pr(P_A[(b, e)], a)
            * pr(P_J[a], j) * pr(P_M[a], m))

# Joint probability: John and Mary call, alarm rang, no burglary, no earthquake
print("P(J, M, A, not B, not E) =", round(joint(False, False, True, True, True), 6))

# Posterior probability: P(Burglary | John calls, Mary calls)
total = {True: 0, False: 0}
for b, e, a in product([True, False], repeat=3):
    total[b] += joint(b, e, a, True, True)

print("P(Burglary | J, M) =", round(total[True] / (total[True] + total[False]), 4))
