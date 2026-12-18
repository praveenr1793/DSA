from collections import defaultdict


class Graph:
    def __init__(self, vertices):
        self.V = vertices

        self.graph = defaultdict(list)

    def addEdge(self, u, v):
        self.graph[u].append(v)

    def dfs(self, node, d, visited, path):
        if node == d:
            path.append(node)
            print(path)
            path.pop()
            return

        path.append(node)
        visited[node] = True

        for v in self.graph[node]:
            if not visited[v]:
                self.dfs(v, d, visited, path)

        visited[node] = False
        path.pop()

    def findAllPaths(self, s, d):
        # Write your code here
        path = []
        visited = [False] * self.V
        self.dfs(s, d, visited, path)

        return None


# Create a graph given in the above diagram
g = Graph(4)
g.addEdge(0, 1)
g.addEdge(0, 2)
g.addEdge(0, 3)
g.addEdge(2, 0)
g.addEdge(2, 1)
g.addEdge(1, 3)

s = 2
d = 3
g.findAllPaths(s, d)
