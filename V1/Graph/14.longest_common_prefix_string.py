# Write a function to find the longest common prefix string amongst an array of strings. If there is no common prefix, return an empty string


class TrieNode:
    def __init__(self) -> None:
        self.is_leaf = False
        self.charecters = {}


def insert(root, word):
    node = root

    for char in word:
        node = node.charecters.setdefault(char, TrieNode())


def commonPrefix(arr, n):
    # Write Your code here
    root = TrieNode()
    for word in arr:
        insert(root, word)

    curr = root
    prefix = []
    while curr and len(curr.charecters) == 1 and not curr.is_leaf:
        for key, val in curr.charecters.items():
            prefix.append(key)
            curr = val
    return prefix


if __name__ == "__main__":
    arr = ["flower", "flow", "flight"]
    arr2 = ["dog", "racecar", "car"]
    n = len(arr2)

    ans = commonPrefix(arr2, n)
    print(ans)
