# Design the autocomplete feature for example : Google search auto suggestion .Desired Complexity O(Length of the word) and Space Complexity O(1) Asked in : GoogleApple


class TrieNode:
    def __init__(self) -> None:
        self.is_leaf = False
        self.map = {}


class Trie:
    def __init__(self) -> None:
        self.root = TrieNode()

    def insert(self, word):
        node = self.root

        for char in word:
            node = node.map.setdefault(char, TrieNode())

        node.is_leaf = True

    def get_location_of_strin_in_trie(self, string, root, ind):
        if ind == len(string):
            return root
        if string[ind] in root.map.keys():
            self.result.append(string[ind])
            root = root.map[string[ind]]
            return self.get_location_of_strin_in_trie(string, root, ind + 1)

    def get_suggestion(self, string):
        self.result = []
        root = self.root
        node = self.get_location_of_strin_in_trie(string, root, 0)

        if node.is_leaf:
            print("no charecters further") # or word not found
            return
        self.suggestion(node)

    def suggestion(self, root):
        if root.is_leaf:
            print("".join(self.result))
            return

        for ch, node in root.map.items():
            self.result.append(ch)
            self.suggestion(node)
            self.result.pop()


t = Trie()

words = ["GRACE", "GREAT", "GRAND"]
# words = ["dislike", "disown", "disarm"]

for w in words:
    t.insert(w)

string = "GR"
t.get_suggestion(string)


#$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
# Design the autocomplete feature for example : Google search auto suggestion .Desired Complexity O(Length of the word) and Space Complexity O(1) Asked in : GoogleApple


class TrieNode:
    def __init__(self) -> None:
        self.is_leaf = False
        self.map = {}


class Trie:
    def __init__(self) -> None:
        self.root = TrieNode()

    def insert(self, word):
        node = self.root

        for char in word:
            node = node.map.setdefault(char, TrieNode())

        node.is_leaf = True

    def get_location_of_strin_in_trie(self, string, root, ind):
        if ind == len(string):
            return root
        if string[ind] in root.map.keys():
            self.result.append(string[ind])
            root = root.map[string[ind]]
            return self.get_location_of_strin_in_trie(string, root, ind + 1)

    def get_suggestion(self, string):
        self.result = []
        root = self.root
        node = self.get_location_of_strin_in_trie(string, root, 0)

        if node.is_leaf:
            print("no charecters further")
        self.suggestion(node, string)

    def suggestion(self, root, str):
        if root.is_leaf:
            # print("".join(self.result))
            print(str)
            return

        for ch, node in root.map.items():
            self.result.append(ch)
            self.suggestion(node, str+ch)
            self.result.pop()


t = Trie()

words = ["GRACE", "GREAT", "GRAND"]
# words = ["dislike", "disown", "disarm"]

for w in words:
    t.insert(w)

string = "GR"
t.get_suggestion(string)
