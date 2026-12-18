# Write a function that returns true if a given undirected graph is tree and false otherwise. For example, the following graph is a tree.
# Graph is a Tree or Not
# Asked In: MicrosoftQualcomm

from collections import defaultdict


class Graph:
    def __init__(self, V):
        self.V = V
        self.graph = defaultdict(list)

    def addEdge(self, v, w):
        self.graph[v].append(w)
        self.graph[w].append(v)

    def has_cycle(self, curr_node, visited, parent):
        visited[curr_node] = True

        for next_node in self.graph[curr_node]:
            if not visited[next_node]:
                self.has_cycle(next_node, visited, curr_node)

            elif next_node != parent:
                return True


    def isTree(self):
        # Write your code Here
        is_cycle = False
        is_connected = True

        visited = [False] * self.V

        for node in range(self.V):
            if not visited[node]:
                if self.has_cycle(node, visited, None):
                    is_cycle = True
                    break

        if not is_cycle:
            if any(i == False for i in visited):
                    is_connected =  False

        return True if not is_cycle and is_connected else False


g1 = Graph(5)
g1.addEdge(1, 0)
g1.addEdge(0, 2)
g1.addEdge(0, 3)
g1.addEdge(3, 4)

g2 = Graph(5)
g2.addEdge(1, 0)
g2.addEdge(0, 2)
g2.addEdge(2, 1)
g2.addEdge(0, 3)
g2.addEdge(3, 4)


# Driver program to test above functions
g1 = Graph(5)
g1.addEdge(1, 0)
g1.addEdge(0, 2)
g1.addEdge(0, 3)
g1.addEdge(3, 4)
print ("Graph is a Tree" if g1.isTree() == True \
                          else "Graph is a not a Tree")
 
g2 = Graph(5)
g2.addEdge(1, 0)
g2.addEdge(0, 2)
g2.addEdge(2, 1)
g2.addEdge(0, 3)
g2.addEdge(3, 4)
print ("Graph is a Tree" if g2.isTree() == True \
                          else "Graph is a not a Tree")
