# Sudoku Solving Problem - 1
# Asked In: MicrosoftAmazonFlipkartOracle
# Given a sudoko puzzle, solve this sudoko puzzle by using backtracking algorithm Asked in : Microsoft, Amazon, Flipkart, Oracle

# Example:

# Note:
# The given board contain only digits 1-9
# You may assume that the given Sudoku puzzle will have a single unique solution.
# The given board size is always 9x9
# Hint : Use Recursion to very Numbers[1-9] for every empty cell
# Problem level: Hard


class Sudoku:
    def __init__(self, mat) -> None:
        self.mat = mat
        self.box_index = lambda row, col: (row // 3) * 3 + (col // 3)

        # alternative [[0]*10 for row in range(9)]
        self.check_row = [[0 for col in range(10)] for row in range(9)]
        self.check_col = [[0 for col in range(10)] for row in range(9)]
        self.check_box = [[0 for col in range(10)] for row in range(9)]

        for r in range(9):
            for c in range(9):
                num = self.mat[r][c]
                if num != 0:
                    bi = self.box_index(r, c)
                    self.check_row[r][num] = 1
                    self.check_col[c][num] = 1
                    self.check_box[bi][num] = 1

    def is_safe(self, row, col, bi, num):
        return (
            not self.check_row[row][num]
            and not self.check_col[col][num]
            and not self.check_box[bi][num]
        )

    def is_valid(self, puzzle, guess, row, col):  # alternative for is_safe()
        # figures out whether the guess at the row/col of the puzzle is a valid guess
        # returns True or False

        # for a guess to be valid, then we need to follow the sudoku rules
        # that number must not be repeated in the row, column, or 3x3 square that it appears in

        # let's start with the row
        row_vals = puzzle[row]
        if guess in row_vals:
            return False  # if we've repeated, then our guess is not valid!

        col_vals = [puzzle[i][col] for i in range(9)]
        if guess in col_vals:
            return False

        # and then the square
        row_start = (row // 3) * 3  # 10 // 3 = 3, 5 // 3 = 1, 1 // 3 = 0
        col_start = (col // 3) * 3

        for r in range(row_start, row_start + 3):
            for c in range(col_start, col_start + 3):
                if puzzle[r][c] == guess:
                    return False

        return True

    def find_empty_location(self):
        for r in range(9):
            for c in range(9):
                if self.mat[r][c] == 0:
                    return r, c
        return None, None

    def solve(self):
        row, col = self.find_empty_location()
        print(row, col)
        if row is None:
            return True
        bi = self.box_index(row, col)
        for num in range(1, 10):
            if self.is_safe(row, col, bi, num):
                # if self.is_valid(self.mat, num, row, col): --> for is_Valid()  alternative
                self.mat[row][col] = num
                self.check_row[row][num] = 1
                self.check_col[col][num] = 1
                self.check_box[bi][num] = 1

                if self.solve():
                    return True
                self.mat[row][col] = 0
                self.check_row[row][num] = 0
                self.check_col[col][num] = 0
                self.check_box[bi][num] = 0
        return False


# Driver main function to test above functions
if __name__ == "__main__":
    # assigning values to the grid

    grid = [
        [3, 0, 6, 5, 0, 8, 4, 0, 0],
        [5, 2, 0, 0, 0, 0, 0, 0, 0],
        [0, 8, 7, 0, 0, 0, 0, 3, 1],
        [0, 0, 3, 0, 1, 0, 0, 8, 0],
        [9, 0, 0, 8, 6, 3, 0, 0, 5],
        [0, 5, 0, 0, 9, 0, 6, 0, 0],
        [1, 3, 0, 0, 0, 0, 2, 5, 0],
        [0, 0, 0, 0, 0, 0, 0, 7, 4],
        [0, 0, 5, 2, 0, 6, 3, 0, 0],
    ]

    s = Sudoku(grid)

    print(s.solve())
    print(s.mat)
