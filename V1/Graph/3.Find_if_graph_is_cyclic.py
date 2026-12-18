# Given a undirected graph, write an algorithm to find out whether graph contains cycle or not in Time Complexity O(Vertex + Edge) and Space Complexity O(Vertex) : Asked in : Adobe, MakemyTrip, Intuit

class Graph:
    def __init__(self, vertices):
        self.vertices = vertices
        self.map = {i:[] for i in range( vertices) }

    def add_edge(self, src, dest):
        self.map[src].append(dest)
        self.map[dest].append(src)

    def print_graph(self):
        for ver in self.map:
            print(f"{ver}-->{self.map[ver]}")

    def is_cyclic(self):
        visited=[False]*self.vertices

        for i in range(self.vertices):
            if not visited[i]:

                if self.is_cyclic_present(i, visited, -1):#(current_node, visited, parent)
                    return True

        return False

    def is_cyclic_present(self, index, visited, parent):
        # Mark the current node as visited 
        visited[index]=True

        #explore all the branches till depth(DFS)
        for ver in self.map[index]:

            # If the node is not visited then recursion on it
            if not visited[ver]:
                self.is_cyclic_present(ver, visited, index)

            # If an adjacent vertex is visited and not parent of current vertex,then there is a cycle 
            elif ver!=parent:
                return True

if __name__=='__main__':
    g = Graph(5)
    g.add_edge(1, 0) 
    g.add_edge(1, 2) 
    g.add_edge(2, 0) 
    g.add_edge(0, 3) 
    g.add_edge(3, 4) 
    # g.print_graph()
    print(f"Is the graph cyclic?: {g.is_cyclic()}")


