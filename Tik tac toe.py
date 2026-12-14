
import math


def print_board(board):
    for i in range(0, 9, 3):
        print(" | ".join(board[i:i+3]))
        if i < 6:
            print("--+---+--")


def check_winner(board, player):
    winning_positions = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in winning_positions:
        if board[a] == board[b] == board[c] == player:
            return True

    return False



def minimax(board, is_maximizing, depth=0):
    if check_winner(board, "O"):
        return 10 - depth

    if check_winner(board, "X"):
        return depth - 10

    if " " not in board:
        return 0

    if is_maximizing:
        best_score = -math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(board, False, depth + 1)
                board[i] = " "
                best_score = max(best_score, score)

        return best_score

    else:
        best_score = math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(board, True, depth + 1)
                board[i] = " "
                best_score = min(best_score, score)

        return best_score

def best_move(board):
    best_score = -math.inf
    move = -1

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, False, 1)
            board[i] = " "

            if score > best_score:
                best_score = score
                move = i

    return move



board = [" "] * 9

print("TIC-TAC-TOE")
print("You are X and AI is O")

while True:
    print_board(board)

    try:
        position = int(input("Enter position (1-9): ")) - 1
    except ValueError:
        print("Please enter a valid number.")
        continue

    if position < 0 or position > 8 or board[position] != " ":
        print("Invalid position. Try again.")
        continue

    board[position] = "X"

    if check_winner(board, "X"):
        print_board(board)
        print("You win!")
        break

    if " " not in board:
        print_board(board)
        print("Game Draw!")
        break

    print("AI is thinking...")
    move = best_move(board)
    board[move] = "O"

    if check_winner(board, "O"):
        print_board(board)
        print("AI wins!")
        break

    if " " not in board:
        print_board(board)
        print("Game Draw!")
        break
