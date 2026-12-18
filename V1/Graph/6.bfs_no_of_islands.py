# Given a 2d grid map of '1's (land) and '0's (water), count the number of islands in Time Complexity O(Vertices + Edges) . Asked in : Citrix, Informatica, Expedia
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
    q = deque()

    q.append((i, j))

    visited[i][j] = True

    while q:
        x, y = q.popleft()

        for k in range(8):
            if is_valid(mat, x+row[k], y+col[k], visited):
                visited[ x+row[k]][y+col[k]]=True
                q.append((x+row[k], y+col[k]))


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
    for i in range(M):
        for j in range(N):
            if mat[i][j] == 1 and not visited[i][j]:
                BFS(mat, visited, i, j)
                island += 1

    print(f"Total no of Islands: {island}")
