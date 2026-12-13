# TicTacToe ideal bot (gpt)
me = None
opp = None

# G‘olibni tekshiruvchi funksiya
def winner(board):
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != '.':
            return board[i][0]
        if board[0][i] == board[1][i] == board[2][i] != '.':
            return board[0][i]
    if board[0][0] == board[1][1] == board[2][2] != '.':
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != '.':
        return board[0][2]
    return None

# Maydon to‘liq to‘ldimi
def full(board):
    return all(c != '.' for r in board for c in r)

# Minimax algoritmi + Alpha-Beta pruning
def minimax(board, maximizing, alpha, beta):
    w = winner(board)
    if w == me:
        return 10
    if w == opp:
        return -10
    if full(board):
        return 0

    if maximizing:
        best = -100
        for i in range(3):
            for j in range(3):
                if board[i][j] == '.':
                    board[i][j] = me
                    best = max(best, minimax(board, False, alpha, beta))
                    board[i][j] = '.'
                    alpha = max(alpha, best)
                    if beta <= alpha:
                        return best
        return best
    else:
        best = 100
        for i in range(3):
            for j in range(3):
                if board[i][j] == '.':
                    board[i][j] = opp
                    best = min(best, minimax(board, True, alpha, beta))
                    board[i][j] = '.'
                    beta = min(beta, best)
                    if beta <= alpha:
                        return best
        return best

# Yurishni tanlash (markaz → burchak → qirra)
priority = [(1,1), (0,0), (0,2), (2,0), (2,2), (0,1), (1,0), (1,2), (2,1)]

def main(maydon: str, belgi: str) -> int:
    global me, opp
    me = belgi
    opp = 'O' if me == 'X' else 'X'

    # Maydonni 2D ro‘yxatga o‘tkazish
    cells = [c for c in maydon if c in ('.', 'X', 'O')]
    board = [cells[i:i+3] for i in range(0, 9, 3)]

    best_score = -100
    best_move = None

    for i, j in priority:
        if board[i][j] == '.':
            board[i][j] = me
            score = minimax(board, False, -100, 100)
            board[i][j] = '.'
            if score > best_score:
                best_score = score
                best_move = (i + 1, j + 1)

    return best_move[0] * 10 + best_move[1]
