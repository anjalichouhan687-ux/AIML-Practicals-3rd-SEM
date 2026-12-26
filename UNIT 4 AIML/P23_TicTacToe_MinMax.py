# Practical 23: Tic-Tac-Toe with Min-Max (you = X, computer = O)

wins = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]

def winner(b):
    for i, j, k in wins:
        if b[i] != " " and b[i] == b[j] == b[k]:
            return b[i]
    return None

def minimax(b, is_max):
    w = winner(b)
    if w == "O": return 1
    if w == "X": return -1
    if " " not in b: return 0
    scores = []
    for i in range(9):
        if b[i] == " ":
            b[i] = "O" if is_max else "X"
            scores.append(minimax(b, not is_max))
            b[i] = " "
    return max(scores) if is_max else min(scores)

def best_move(b):
    best_score, move = -2, None
    for i in range(9):
        if b[i] == " ":
            b[i] = "O"
            score = minimax(b, False)
            b[i] = " "
            if score > best_score:
                best_score, move = score, i
    return move

def show(b):
    for r in range(0, 9, 3):
        print(" " + " | ".join(b[r:r+3]))
        if r < 6:
            print("---+---+---")

board = [" "] * 9
print("Positions are numbered 1 to 9, left to right, top to bottom.")
while True:
    show(board)
    choice = input("Your move (1-9): ")
    if not choice.isdigit() or not 1 <= int(choice) <= 9 or board[int(choice) - 1] != " ":
        print("Invalid move, try again.")
        continue
    board[int(choice) - 1] = "X"
    if winner(board) or " " not in board:
        break
    board[best_move(board)] = "O"
    if winner(board) or " " not in board:
        break

show(board)
print("Winner:", winner(board) if winner(board) else "Draw")
