# Knight Walk Problem

# Given a square chessboard of N x N size, the position of Knight and position of a target is given. We need to find out minimum steps a Knight will take to reach the target position Asked in : Amazon, WalmartLabs

# Asked In: AmazonWalmartLabs

from collections import deque


# queue node used in BFS
class Node:
    # (x, y) represents chess board coordinates
    # dist represent its minimum distance from the source
    def __init__(self, x, y, dist=0):
        self.x = x
        self.y = y
        self.dist = dist

    # we need to implement hashCode() and equals()
    def __hash__(self):
        return hash((self.x, self.y, self.dist))

    def __eq__(self, other):
        return (self.x, self.y, self.dist) == (other.x, other.y, other.dist)


# Below lists details all 8 possible movements for a knight
row = [2, 2, -2, -2, 1, 1, -1, -1]
col = [-1, 1, 1, -1, 2, -2, 2, -2]


def is_valid(x, y, board, visited):
    if x >= 0 and x < N and y >= 0 and y < N and board[x][y] == 0 and not visited[x][y]:
        return True
    return False


# Find minimum number of steps taken by the knight
# from source to reach destination using BFS
def BFS(src, dest, N):
    # Practise Yourself :  Write your code Here
    q = deque()
    board = [[0 for c in range(N)] for r in range(N)]

    visited = board

    q.append(src)
    node = None
    while deque:
        node = q.popleft()
        visited[node.x][node.y] = 1

        if node.x == dest.x and node.y == dest.y:
            return node.dist
        for i in range(8):
            x = node.x + row[i]
            y = node.y + col[i]

            if is_valid(x, y, board, visited):
                q.append(Node(x, y, node.dist + 1))
    return float('inf')


if __name__ == "__main__":
    N = 8

    src = Node(0, 7)  # source coordinates
    dest = Node(7, 0)  # destination coordinates

    print("Minimum number of steps required is", BFS(src, dest, N))