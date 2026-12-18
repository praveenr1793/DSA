# The topological sort algorithm takes a directed graph and returns an array of the nodes where each node appears before all the nodes it points to. Asked in : Accolite, Flipkart

class Graph:

    def __init__(self, vertices) -> None:
        self.vertices = vertices
        self.map = {i:[] for i in range(vertices)}

    def add_edge(self, src, dest):
        self.map[src].append(dest)

    def dfs(self, node, visited, result):
        visited[node] = True

        for i in self.map[node]:
            if not visited[i]:
                self.dfs(i, visited, result)

        result.insert(0, node)

    def topological_sort(self):
        visited = [False]*self.vertices

        result = []

        for node in range(self.vertices):
            if not visited[node]:
                self.dfs(node, visited, result)

        return result

if __name__=='__main__':
    g = Graph(5)
    g.add_edge(0, 1)
    g.add_edge(0, 3)
    g.add_edge(1, 2)
    g.add_edge(2, 3)
    g.add_edge(2, 4)
    g.add_edge(3, 4)


print(g.topological_sort())