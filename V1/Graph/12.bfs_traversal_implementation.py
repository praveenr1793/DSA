# Given a Graph, return the BFS  traversal of its nodes

from collections import defaultdict, deque


# This class represents a directed graph
# using adjacency list representation
class Graph:
    def __init__(self):
        self.graph = defaultdict(list)

    def addEdge(self, u, v):
        self.graph[u].append(v)

    def BFS(self, s):
        q = deque()
        q.append(s)
        visited = [False] * len(self.graph.keys())
        while q:
            current = q.popleft()
            visited[current] = True
            print(current)
            for next in self.graph[current]:
                if not visited[next]:
                    q.append(next)

        # write your code here
        return None


g = Graph()
g.addEdge(0, 1)
g.addEdge(0, 2)
g.addEdge(1, 2)
g.addEdge(2, 0)
g.addEdge(2, 3)
g.addEdge(3, 3)

print("Breadth First Traversal" " (starting from vertex 2)")
g.BFS(2)
