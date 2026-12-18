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

    def check_connected(self, n):
        for ver in range(n):
            vertices = [False]*n
            self.DFS(ver, vertices)
            if any(i == False for i in vertices):
                return False


        return True

    def DFS(self, ver, visited):

        visited[ver] = True
        #explore all the branches till depth(DFS)
        for val in self.map[ver]:
            # If the node is not visited then recursion on it
            if not visited[val]:
                self.DFS(val, visited)

if __name__=='__main__':
    g = Graph(4)
    g.add_edge(0,1)
    g.add_edge(1,0)
    g.add_edge(1,3)
    g.add_edge(3,0)
    g.add_edge(3,2)
    g.add_edge(2,0)
    g.print_graph()
    print(g.check_connected(4))