# A Trie node
class Trie:
    # Constructor
    def __init__(self):
        self.character = {}
        self.isLeaf = False  # true when node is a leaf node


# Iterative function to insert a String into a Trie
def insert(root, str):
    # start from the root node
    curr = root

    for ch in str:
        # go to the next node (create if path doesn't exists)
        curr = curr.character.setdefault(ch, Trie())

    curr.isLeaf = True


# Below lists details all 8 possible movements from a cell
# (top, right, bottom, left and 4 diagonal moves)
row = [-1, -1, -1, 0, 1, 0, 1, 1]
col = [-1, 1, 0, -1, -1, 1, 0, 1]


# The function returns false if (x, y) is not valid matrix coordinates
# or cell (x, y) is already processed or doesn't lead to the solution
def isSafe(x, y, processed, board, ch):
    return (0 <= x < M) and (0 <= y < N) and not processed[x][y] and (board[x][y] == ch)


# A recursive function to search valid words present in a boggle using trie
def searchBoggle(root, board, i, j, processed, path, result):
    # if leaf node is encountered
    if root.isLeaf:
        # update result with the current word
        result.add(path)

    # mark current cell as processed
    processed[i][j] = True

    # traverse all children of the current Trie node
    for key, value in root.character.items():
        # check for all 8 possible movements from current cell
        for k in range(8):
            # skip if cell is invalid or it is already processed
            # or doesn't lead to any path in the Trie
            if isSafe(i + row[k], j + col[k], processed, board, key):
                searchBoggle(
                    value, board, i + row[k], j + col[k], processed, path + key, result
                )

    # mark current cell as unprocessed
    processed[i][j] = False


# Function to search for given set of words in a boggle
def searchInBoggle(board, words):
    # insert all words into a trie
    root = Trie()
    for word in words:
        insert(root, word)

    # construct a set for storing the result
    result = set()

    # construct a matrix to store whether a cell is processed or not
    processed = [[False for x in range(N)] for y in range(M)]

    # consider each character in the matrix
    for i in range(M):
        for j in range(N):
            ch = board[i][j]  # current character

            # proceed only if current character is child of the Trie root node
            if ch in root.character:
                searchBoggle(root.character[ch], board, i, j, processed, ch, result)

    # print each word in the result set
    print(result)


if __name__ == "__main__":
    board = [
        ["M", "S", "E", "F"],
        ["R", "A", "T", "D"],
        ["L", "O", "N", "E"],
        ["K", "A", "F", "B"],
    ]

    (M, N) = (len(board), len(board[0]))

    words = ["START", "NOTE", "SAND", "STONED"]
    searchInBoggle(board, words)
