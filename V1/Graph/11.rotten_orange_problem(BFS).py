# A matrix of m*n where each cell in the matrix have Fresh,Rotten and Empty Cell. Write algorithm to find minimum time required so that all the oranges become rotten in Time Complexity O(m*n) and Space Complexity O*m*n) i.e extra matrix space Asked in : Microsoft, Amazon, Expedia

# [In a given matrix , each cell can have one of three values:

# the value 0 representing an empty cell;
# the value 1 representing a fresh orange;
# the value 2 representing a rotten orange.
# Every minute, any fresh orange that is adjacent (4-directionally) to a rotten orange becomes rotten.

# Return the minimum number of minutes that must elapse until no cell has a fresh orange]
# Input: [[2,1,1],[1,1,0],[0,1,1]]

# Input: [[2,1,1],[0,1,1],[1,0,1]]

from collections import namedtuple, deque

Orange = namedtuple("Orange", ["x", "y", "time"])


def find_rotten(graph):
    rotten = []
    row = len(graph)
    col = len(graph[0])

    for i in range(row):
        for j in range(col):
            if graph[i][j] == 2:
                rotten.append(Orange(i, j, 0))

    return rotten


def find_adjacent(matrix, x, y, time):
    adjacent = []
    row = len(matrix)
    col = len(matrix[0])

    if x >= 0 and x < row and y >= 0 and y < col:
        if x - 1 >= 0 and matrix[x - 1][y] == 1:  # up
            adjacent.append(Orange(x - 1, y, time + 1))
            matrix[x - 1][y] = 2

        if x + 1 < row and matrix[x + 1][y] == 1:  # down
            adjacent.append(Orange(x + 1, y, time + 1))
            matrix[x + 1][y] = 2

        if y + 1 < col and matrix[x][y + 1] == 1:  # right
            adjacent.append(Orange(x, y + 1, time + 1))
            matrix[x][y + 1] = 2

        if y - 1 >= 0 and matrix[x][y - 1] == 1:  # 4left
            adjacent.append(Orange(x, y - 1, time + 1))
            matrix[x][y - 1] = 2
    return adjacent


def is_rotten_exist(matrix):
    for row in matrix:
        for ritem in row:
            if ritem == 1:
                return True
    return False


def rotten_orange(graph):
    queue = deque(find_rotten(graph))
    current = None
    while queue:
        current = queue.popleft()
        adj = find_adjacent(graph, current.x, current.y, current.time)
        queue.extend(adj)

    if is_rotten_exist(graph):
        return -1
    return current.time


if __name__ == "__main__":
    graph = [[2, 1, 0, 2, 1], [1, 0, 1, 2, 1], [1, 0, 0, 2, 1]]
    print(rotten_orange(graph))
