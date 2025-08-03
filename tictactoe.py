"""
Tic Tac Toe Player
"""

import math
import copy

X = "X"
O = "O"
EMPTY = None
winning_patterns = [
    # Rows
    [(0, 0), (0, 1), (0, 2)],
    [(1, 0), (1, 1), (1, 2)],
    [(2, 0), (2, 1), (2, 2)],
    
    # Columns
    [(0, 0), (1, 0), (2, 0)],
    [(0, 1), (1, 1), (2, 1)],
    [(0, 2), (1, 2), (2, 2)],
    
    # Diagonals
    [(0, 0), (1, 1), (2, 2)],
    [(0, 2), (1, 1), (2, 0)]
]


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    if sum(cell == EMPTY for row in board for cell in row) % 2 != 0:
        return X
    return O

def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    possible_moves = []
    for i, row in enumerate(board):
        for j, cell in enumerate(row):
            if cell == EMPTY:
                possible_moves.append((i, j))
    return possible_moves


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    current_player = player(board)
    new_board = copy.deepcopy(board)
    new_board[action[0]][action[1]] = current_player
    return new_board


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    winner = utility(board)
    if winner == 1:
        return X
    elif winner == -1:
        return O
    else:
        return None

def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    
    if not any(EMPTY in row for row in board) or winner(board):
        return True
    return False


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    for pattern in winning_patterns:
        x_count = 0
        o_count = 0
        for i, j in pattern:
            if board[i][j] == 'X':
                x_count += 1
            elif board[i][j] == 'O':
                o_count += 1
        if x_count == 3:
            return 1  # X wins
        elif o_count == 3:
            return -1  # O wins
    return 0  # Draw or unfinished

def minimax(board):
    ai_player = player(board)

    def recursion(board, player):
        if terminal(board):
            return utility(board), None

        possible_moves = actions(board)
        opponent = O if player == X else X
        
        if player == O:
            winner_score = 1
            best_move = None
            for i,j in possible_moves:
                new_board = copy.deepcopy(board)
                new_board[i][j] = player
                score, _ = recursion(new_board, opponent)
                winner_score = min(winner_score, score)
                if score == winner_score:
                    best_move = (i,j)
            return winner_score, best_move
        else:
            winner_score = -1
            best_move = None
            for i,j in possible_moves:
                new_board = copy.deepcopy(board)
                new_board[i][j] = player
                score, _ = recursion(new_board, opponent)
                winner_score = max(winner_score, score)
                if score == winner_score:
                    best_move = (i,j)
            return winner_score, best_move

    _, action = recursion(board, ai_player)

    return action