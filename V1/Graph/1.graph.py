# design graph and perform the traversal process with complete code

class Graph:
    def __init__(self, vertices):
        self.map = {}
        self.vertices = vertices

        for i in range (vertices):
            self.map[i] = []

    def add_edge(self, src, dest):
        self.map[src].append(dest)
        self.map[dest].append(src)

    def print_graph(self):
        for i in range(self.vertices):
            print(f"{i} ----> {self.map[i]}")

if __name__=='__main__':
    g = Graph(5)
    g.add_edge(1,3)
    g.add_edge(1,2)
    g.add_edge(2,4)
    g.add_edge(3,4)
    g.add_edge(1,4)
    g.add_edge(0,3)
    g.print_graph()