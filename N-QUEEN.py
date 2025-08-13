def solve_nqueens(n=4):
    solutions = []
    cols = set()
    diag1 = set()  # r - c
    diag2 = set()  # r + c
    board = [-1] * n  # board[r] = c

    def backtrack(r):
        if r == n:
            solutions.append(board.copy())
            return
        for c in range(n):
            if c in cols or (r - c) in diag1 or (r + c) in diag2:
                continue
            # place
            board[r] = c
            cols.add(c)
            diag1.add(r - c)
            diag2.add(r + c)

            backtrack(r + 1)

            # remove (backtrack)
            cols.remove(c)
            diag1.remove(r - c)
            diag2.remove(r + c)
            board[r] = -1

    backtrack(0)
    return solutions

def render(board):
    n = len(board)
    lines = []
    for r in range(n):
        row = ['.'] * n
        row[board[r]] = 'Q'
        lines.append(' '.join(row))
    return '\n'.join(lines)

# run
ans = solve_nqueens(4)
print(f"num_answer: {len(ans)}")
for i, b in enumerate(ans, 1):
    print(f"\nanswer {i}:")
    print(render(b))
