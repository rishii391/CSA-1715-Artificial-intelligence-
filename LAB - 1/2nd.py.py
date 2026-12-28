def solve(r):
    if r == 8:
        print(board)
        return True
    for c in range(8):
        if c not in board[:r] and all(abs(board[i]-c)!=r-i for i in range(r)):
            board[r]=c
            if solve(r+1):
                return True
    return False

board=[-1]*8
solve(0)
#output
[0, 4, 7, 5, 2, 6, 1, 3]
