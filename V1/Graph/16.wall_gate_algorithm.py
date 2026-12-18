# You are given a m x n 2D grid initialized with these three possible values. -1 - A wall or an obstacle. 0 - A gate. INF - Infinity means an empty room Fill each empty room with the distance to its nearest gate. If it is impossible to reach a gate
# GoogleWalmartLabs


class QE:
    def __init__(self, i, j, dist) -> None:
        self.i = i
        self.j = j
        self.dist = dist


class Solution:
    def is_empty(self, rooms, x, y):
        if (
            (x >= 0)
            and (x < self.M)
            and (y >= 0)
            and (y < self.N)
            and rooms[x][y] == float("Inf")
        ):
            return True
        return False

    def wallsAndGates(self, rooms):
        # Write your code here
        self.M, self.N = len(rooms), len(rooms[0])
        queue = []
        for i in range(self.M):
            for j in range(self.N):
                if rooms[i][j] == 0:
                    queue.append(QE(i, j, 0))

        while queue:
            room = queue.pop(0)

            if self.is_empty(rooms, room.i - 1, room.j):
                queue.append(QE(room.i - 1, room.j, room.dist + 1))
                rooms[room.i - 1][room.j] = room.dist + 1

            if self.is_empty(rooms, room.i + 1, room.j):
                queue.append(QE(room.i + 1, room.j, room.dist + 1))
                rooms[room.i + 1][room.j] = room.dist + 1

            if self.is_empty(rooms, room.i, room.j - 1):
                queue.append(QE(room.i, room.j - 1, room.dist + 1))
                rooms[room.i][room.j - 1] = room.dist + 1

            if self.is_empty(rooms, room.i, room.j + 1):
                queue.append(QE(room.i, room.j + 1, room.dist + 1))
                rooms[room.i][room.j + 1] = room.dist + 1

        return rooms


rooms = [
    [float("Inf"), -1, 0, float("Inf")],
    [float("Inf"), float("Inf"), float("Inf"), -1],
    [float("Inf"), -1, float("Inf"), -1],
    [0, -1, float("Inf"), float("Inf")],
]

test = Solution()
print(test.wallsAndGates(rooms))
