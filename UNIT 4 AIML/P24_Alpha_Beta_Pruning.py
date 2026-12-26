# Practical 24: Alpha-Beta Pruning vs plain Min-Max

tree = [[[3, 5], [6, 9]], [[1, 2], [0, -1]]]
visited = 0

def minimax(node, is_max):
    global visited
    if isinstance(node, int):
        visited += 1
        return node
    values = [minimax(child, not is_max) for child in node]
    return max(values) if is_max else min(values)

def alphabeta(node, is_max, alpha, beta):
    global visited
    if isinstance(node, int):
        visited += 1
        return node
    best = float("-inf") if is_max else float("inf")
    for child in node:
        value = alphabeta(child, not is_max, alpha, beta)
        if is_max:
            best = max(best, value)
            alpha = max(alpha, best)
        else:
            best = min(best, value)
            beta = min(beta, best)
        if alpha >= beta:        # prune remaining children
            break
    return best

visited = 0
print("Min-Max value:", minimax(tree, True), "| leaves checked:", visited)

visited = 0
print("Alpha-Beta value:", alphabeta(tree, True, float("-inf"), float("inf")),
      "| leaves checked:", visited)
