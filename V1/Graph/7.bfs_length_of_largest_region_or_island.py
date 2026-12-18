# Consider a matrix with rows and columns, where each cell contains either a ‘0’ or a ‘1’ and any cell containing a 1 is called a filled cell. Two cells are said to be connected if they are adjacent to each other horizontally, vertically, or diagonally. If one or more filled cells are also connected, they form a region. find the length of the largest region

from collections import deque


row = [-1, -1, -1, 0, 0, 1, 1, 1]
col = [-1, 0, 1, -1, 1, -1, 0, 1]


def is_valid(mat, i, j, visited):
    return (
        (i >= 0)
        and (j >= 0)
        and (i < len(mat))
        and (j < len(mat[0]))
        and mat[i][j] == 1
        and not visited[i][j]
    )


def BFS(mat, visited, i, j):
    count = 0
    q = deque()

    q.append((i, j))

    visited[i][j] = True

    while q:
        x, y = q.popleft()
        count += 1

        for k in range(8):
            if is_valid(mat, x + row[k], y + col[k], visited):
                visited[x + row[k]][y + col[k]] = True
                q.append((x + row[k], y + col[k]))
    return count


if __name__ == "__main__":
    mat = [
        [0, 0, 1, 1, 0],
        [1, 0, 1, 1, 0],
        [0, 1, 0, 0, 0],
        [0, 0, 0, 0, 1],
        [0, 0, 1, 1, 0],
    ]

    M, N = len(mat), len(mat[0])

    # visited = [[False] * N] * M
    visited = [[False for i in range(N)] for i in range(M)]
    island = 0
    max_count = 0
    reg_count = 0
    for i in range(M):
        for j in range(N):
            if mat[i][j] == 1 and not visited[i][j]:
                reg_count = BFS(mat, visited, i, j)
                island += 1
                max_count = reg_count if reg_count > max_count else max_count

    print(f"Total no of Islands: {island}")
    print(f"Largest region is with size: {max_count}")
