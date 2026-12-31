


# Next: Word Search — LeetCode 79 (Medium). This uses DFS with backtracking, which you’ve encountered before, but the challenge is applying it to a grid.

# You are given a board of letters and a word. Determine whether the word can be formed by moving from one cell to a neighbouring cell. You may move up, down, left, or right. You cannot use the same cell twice in one word.

# Examples
# board = [
#     ["A", "B", "C", "E"],
#     ["S", "F", "C", "S"],
#     ["A", "D", "E", "E"]
# ]
# Word	Output	Explanation
# "ABCCED"	True	A path exists through adjacent cells.
# "SEE"	True	Start at S in the second row, then reach two adjacent Es.
# "ABCB"	False	Forming it would require reusing the B cell.
from collections import deque

class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        rows = len(board)
        cols = len(board[0])
        visited = set()

        def search(row: int, col: int, index: int) -> bool:
            # This cell must match the letter we currently need.
            if board[row][col] != word[index]:
                return False

            # We have matched the final letter.
            if index == len(word) - 1:
                return True

            visited.add((row, col))

            for row_change, col_change in (
                (-1, 0), (1, 0), (0, -1), (0, 1)
            ):
                new_row = row + row_change
                new_col = col + col_change

                if (
                    0 <= new_row < rows
                    and 0 <= new_col < cols
                    and (new_row, new_col) not in visited
                ):
                    if search(new_row, new_col, index + 1):
                        return True

            # This path failed. Let another path use this cell.
            visited.remove((row, col))
            return False

        # The first letter could start anywhere on the board.
        for row in range(rows):
            for col in range(cols):
                if search(row, col, 0):
                    return True

        return False


board = [
    ["A", "B", "C", "E"],
    ["S", "F", "C", "S"],
    ["A", "D", "E", "E"]
]

print(exist(board,"ABCCED"))