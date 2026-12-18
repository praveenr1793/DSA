# You receive a list of non-empty words from the dictionary, where words are sorted lexicographically by the rules of this new language used by aliens. Write Algorithm to Derive the order of letters in this in Time Complexity O(edges +vertices) Asked in : GoogleWalmartLabsAdobe

from collections import defaultdict


class Graph:
    def __init__(self):
        self.map = defaultdict(list)
        self.visited = defaultdict(int)

    def add_edge(self, src, dest):
        self.map[src].append(dest)

        if not self.visited[src]:
            self.visited[src] = 0
        self.visited[dest] += 1

        if not self.map[dest]:
            self.map[dest] = []

    def find_order_of_charecter(self, words):  # create graph from given words
        for ind in range(len(words) - 1):  # sliding window that compares two adj words
            w1 = words[ind]
            w2 = words[ind + 1]

            i = 0
            while i < len(w1) and i < len(w2):
                if w1[i] != w2[i]:
                    self.add_edge(w1[i], w2[i])
                    break
                i += 1

    def dfs(self, node, visited, result):
        visited[node] = True

        for i in self.map[node]:
            if not visited[i]:
                self.dfs(i, visited, result)

        result.insert(0, node)

    def topological_sort(self):
        visited = {key: False for key in self.map.keys()}

        result = []

        for node in self.map:
            if not visited[node]:
                self.dfs(node, visited, result)

        return result


    def topologicalSort(self, res): #another logic - preffered logic
        for v in self.visited:
            if self.visited[v] == 0: #checking visited 
                for g in self.map[v]:
                    self.visited[g] -= 1
                    self.visited[g] = max(self.visited[g], 0)
                del self.visited[v]
                res.append(v)
                #recursive calls 
                #if not visited again call recursion
                self.topologicalSort(res)
                break

if __name__ == "__main__":
    dictionary = ["cca", "aaa", "aab"]

    g = Graph()
    g.find_order_of_charecter(dictionary)
    print(g.topological_sort())


# **************************************************************************
# You receive a list of non-empty words from the dictionary, where words are sorted lexicographically by the rules of this new language used by aliens. Write Algorithm to Derive the order of letters in this in Time Complexity O(edges +vertices) Asked in : GoogleWalmartLabsAdobe


class Graph2:
    def __init__(self):
        self.map = {}
        self.visited = {}

    def add_edge(self, src, dest):
        self.map.setdefault(src, []).append(dest)

        if src not in self.visited.keys():
            self.visited[src] = 0

        if dest not in self.visited.keys():
            self.visited[dest] = 0
        self.visited[dest] += 1

        if dest not in self.map.keys():
            self.map[dest] = []

    def find_order_of_charecter(self, words):  # create graph from given words
        for ind in range(len(words) - 1):  # sliding window that compares two adj words
            w1 = words[ind]
            w2 = words[ind + 1]

            i = 0
            while i < len(w1) and i < len(w2):
                if w1[i] != w2[i]:
                    self.add_edge(w1[i], w2[i])
                    break
                i += 1

    def dfs(self, node, visited, result):
        visited[node] = True

        for i in self.map[node]:
            if not visited[i]:
                self.dfs(i, visited, result)

        result.insert(0, node)

    def topological_sort(self):
        visited = {key: False for key in self.map.keys()}

        result = []

        for node in self.map:
            if not visited[node]:
                self.dfs(node, visited, result)

        return result


if __name__ == "__main__":
    dictionary = ["cca", "aaa", "aab"]

    g = Graph2()
    g.find_order_of_charecter(dictionary)
    print(g.topological_sort())
