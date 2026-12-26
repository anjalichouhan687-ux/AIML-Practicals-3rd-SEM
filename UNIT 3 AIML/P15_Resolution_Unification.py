# Practical 15: Resolution Principle and Unification (First Order Logic)
# Given: All men are mortal. Socrates is a man.  Prove: Socrates is mortal.
# A literal is a tuple: (sign, predicate, argument). Variables start with '?'.

def is_variable(x):
    return x.startswith("?")

def unify(a, b):
    """Return a substitution that makes a and b equal, or None."""
    if a == b:
        return {}
    if is_variable(a):
        return {a: b}
    if is_variable(b):
        return {b: a}
    return None

def substitute(clause, theta):
    return frozenset((s, p, theta.get(x, x)) for s, p, x in clause)

def resolve(c1, c2):
    results = []
    for l1 in c1:
        for l2 in c2:
            if l1[1] == l2[1] and l1[0] != l2[0]:    # opposite signs
                theta = unify(l1[2], l2[2])
                if theta is not None:
                    new = substitute((c1 - {l1}) | (c2 - {l2}), theta)
                    results.append((new, theta))
    return results

def prove(kb, goal):
    negated = frozenset({(not goal[0], goal[1], goal[2])})
    clauses = kb + [negated]
    i = 1
    while i < len(clauses):
        for j in range(i):
            for new, theta in resolve(clauses[i], clauses[j]):
                if new not in clauses:
                    print("Resolve", show(clauses[i]), "and", show(clauses[j]),
                          "->", show(new), "using", theta)
                    clauses.append(new)
                if not new:                          # empty clause
                    return True
        i += 1
    return False

def show(clause):
    if not clause:
        return "EMPTY"
    return " OR ".join(("" if s else "NOT ") + f"{p}({x})" for s, p, x in sorted(clause))

kb = [
    frozenset({(False, "Man", "?x"), (True, "Mortal", "?x")}),   # Man(x) -> Mortal(x)
    frozenset({(True, "Man", "Socrates")}),
]

if prove(kb, (True, "Mortal", "Socrates")):
    print("\nTheorem proved: Socrates is mortal.")
else:
    print("\nCould not prove the theorem.")
