from flask import Flask, render_template, jsonify, request
import random

app = Flask(__name__)

WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),   # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),   # columns
    (0, 4, 8), (2, 4, 6),              # diagonals
]

# In-memory scores per mode (reset when the server restarts)
scores = {
    "ai": {"x": 0, "o": 0, "draw": 0},
    "two": {"x": 0, "o": 0, "draw": 0},
}


def check_winner(board):
    """Return (winner, line). winner is 'X', 'O', 'draw' or None."""
    for a, b, c in WIN_LINES:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a], [a, b, c]
    if all(board):
        return "draw", []
    return None, []


def minimax(board, is_ai_turn, depth):
    winner, _ = check_winner(board)
    if winner == "O":
        return 10 - depth
    if winner == "X":
        return depth - 10
    if winner == "draw":
        return 0

    moves = [i for i, v in enumerate(board) if not v]
    if is_ai_turn:
        best = -100
        for m in moves:
            board[m] = "O"
            best = max(best, minimax(board, False, depth + 1))
            board[m] = ""
        return best
    best = 100
    for m in moves:
        board[m] = "X"
        best = min(best, minimax(board, True, depth + 1))
        board[m] = ""
    return best


def best_move(board):
    empties = [i for i, v in enumerate(board) if not v]
    results = []
    for m in empties:
        board[m] = "O"
        results.append((minimax(board, False, 1), m))
        board[m] = ""
    top = max(r[0] for r in results)
    return random.choice([m for s, m in results if s == top])


def ai_move(board, difficulty):
    empties = [i for i, v in enumerate(board) if not v]
    if difficulty == "easy":
        return random.choice(empties)
    if difficulty == "medium" and random.random()