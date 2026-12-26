# Practical 16: Semantic Network + Forward Chaining

# facts as (object, relation, value)
facts = {
    ("Tweety", "is_a", "Canary"),
    ("Canary", "is_a", "Bird"),
    ("Bird", "is_a", "Animal"),
    ("Bird", "can", "Fly"),
    ("Animal", "can", "Breathe"),
}

def forward_chain(facts):
    facts = set(facts)
    while True:
        new = set()
        for x, r1, y in facts:
            if r1 != "is_a":
                continue
            for a, r2, b in facts:
                if a == y:                       # inherit from parent
                    new.add((x, r2, b))
        if new <= facts:
            return facts
        for fact in sorted(new - facts):
            print("Inferred:", fact)
        facts |= new

all_facts = forward_chain(facts)

print("\nEverything known about Tweety:")
for x, r, v in sorted(all_facts):
    if x == "Tweety":
        print(f"  Tweety {r} {v}")
