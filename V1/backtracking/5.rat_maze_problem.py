# Given a maze, NxN matrix.matrix[0][0] (left top corner)is the source and matrix[N-1][N-1](right bottom corner) is destination. There are few cells which are blocked, means rat cannot enter into those cells. Rat can move in direction ( forward,down). A rat has to find a path from source to destination Asked in : MakeMyTrip, Yatra, Expedia

# Rat Maze Problem
# Asked In: MakeMyTripYatraExpedia


def is_valid(maze, x, y):
    if x >= 0 and x < r and y >= 0 and y < c and maze[x][y] == 0:
        return True
    return False


def find_path(maze, visited, x, y):#DFS
    if x == (r - 1) and y == (c - 1):
        visited[x][y] = 1
        return True
    if is_valid(maze, x, y):
        visited[x][y] = 1

        if find_path(maze, visited, x, y + 1):
            return True
        if find_path(maze, visited, x + 1, y):
            return True
        visited[x][y] = 0
    return False


if __name__ == "__main__":
    maze = [
        [0, 1, 0, 1, 1],
        [0, 0, 0, 0, 0],
        [1, 0, 1, 0, 1],
        [0, 0, 1, 0, 0],
        [1, 0, 0, 1, 0],
    ]

    r = len(maze)
    c = len(maze[0])

    visited = [[0 for col in range(c)] for row in range(r)]

    if find_path(maze, visited, 0, 0):
        print(visited)
