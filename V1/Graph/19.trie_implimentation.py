# Trie is the data structure very similar to Binary Tree. Trie data structure stores the data in particular fashion, so that retrieval of data became much faster and helps in performance Asked in : NetApp, Intuit, Oracle


class TrieNode:
    def __init__(self, char):
        # the character stored in this node
        self.char = char

        # whether this can be the end of a word
        self.is_end = False

        # a dictionary of child nodes
        # keys are characters, values are nodes
        self.children = {}


class Trie:
    def __init__(self):
        """
        The trie has at least the root node.
        The root node does not store any character
        """
        self.root = TrieNode("")

    def insert(self, word):
        # Loop through each character in the word
        # Check if there is no child containing the character, create a new child for the current node

        node = self.root
        for char in word:
            if char in node.children:
                node = node.children[char]
            else:
                # If a character is not found,
                # create a new node in the trie
                new_node = TrieNode(char)
                node.children[char] = new_node
                node = new_node
        # Mark the end of a word
        node.is_end = True

    def search(self, word):
        """Given an input (a prefix), retrieve all words stored in
        the trie with that prefix
        """
        # Use a variable within the class to keep all possible outputs
        # As there can be more than one word with such prefix

        node = self.root
        # Check if the prefix is in the trie
        for char in word:
            if char in node.children:
                node = node.children[char]
            else:
                # cannot found the word, return Not Found
                return "Not Found"

        return "Found"


t = Trie()
t.insert("sath")
t.insert("guru")
t.insert("grace")
t.insert("all")
t.insert("all is one")
print(t.search("all is one"))