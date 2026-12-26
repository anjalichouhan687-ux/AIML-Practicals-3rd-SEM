# Practical 13: Blocks World - check validity of stacking states

# state: block -> what it is resting on ('table' or another block)
def clear(state, block):
    return block not in state.values()

def on_table(state, block):
    return state[block] == "table"

def is_valid(state):
    supports = [s for s in state.values() if s != "table"]
    if len(supports) != len(set(supports)):      # two blocks on one block
        return False
    for block in state:                          # no loops, no missing blocks
        seen = set()
        current = block
        while current != "table":
            if current in seen or current not in state:
                return False
            seen.add(current)
            current = state[current]
    return True

def show(name, state):
    print(f"\n{name}: {state}")
    print("Valid state:", is_valid(state))
    if is_valid(state):
        for b in state:
            print(f"  on({b}, {state[b]}), clear={clear(state, b)}, on_table={on_table(state, b)}")

show("State 1", {"A": "table", "B": "A", "C": "B"})
show("State 2", {"A": "table", "B": "A", "C": "A"})
show("State 3", {"A": "B", "B": "A"})
