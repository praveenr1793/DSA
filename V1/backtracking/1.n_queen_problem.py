# find an arrangement of N queens on a chess board, such that no queen can attack any other queens on the board. The chess queens can attack in any direction as horizontal, vertical, horizontal and diagonal way [Asked in : VISAIntuit]


def is_safe(mat, r, c):
    i, j = r, c
    while i >= 0 and j >= 0:
        if mat[i][j] == "Q":
            return False
        i -= 1
        j -= 1

    for i in range(c):
        if mat[r][i] == "Q":
            return False

    i, j = r, c
    while i < N and j >= 0:
        if mat[i][j] == "Q":
            return False
        i += 1
        j -= 1

    return True


def nQueen(mat, c):
    if c >= N:
        for i in range(N):
            print(mat[i])
        return True

    for i in range(N):
        if is_safe(mat, i, c):
            mat[i][c] = "Q"

            if nQueen(mat, c + 1):
                return True
            mat[i][c] = "-"
    return False


if __name__ == "__main__":
    # N x N chessboard
    N = 4

    # mat[][] keeps track of position of Queens in
    # the current configuration
    mat = [["-" for x in range(N)] for y in range(N)]

    nQueen(mat, 0)
