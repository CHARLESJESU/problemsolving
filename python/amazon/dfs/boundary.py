# DFS Problem 1: Surrounded Regions

# LeetCode 130 — Surrounded Regions (Medium)

# You are given an m × n matrix containing:

# "X" → blocked region
# "O" → open region

# An "O" region is surrounded if it is completely enclosed by "X" cells.

# Cells are connected only in four directions:

# Up, Down, Left, Right

# Any "O" connected to the boundary cannot be surrounded. Change every surrounded "O" into "X".

# You must modify the original board directly.

# Example 1

# Input:

# board = [
#     ["X", "X", "X", "X"],
#     ["X", "O", "O", "X"],
#     ["X", "X", "O", "X"],
#     ["X", "O", "X", "X"]
# ]

# Output:

# [
#     ["X", "X", "X", "X"],
#     ["X", "X", "X", "X"],
#     ["X", "X", "X", "X"],
#     ["X", "O", "X", "X"]
# ]

# Explanation:

# The connected region containing (1,1), (1,2), and (2,2) is completely enclosed by "X", so those cells become "X".

# The cell (3,1) remains "O" because it is on the boundary.

# Example 2

# Input:

# board = [["O"]]

# Output:

# [["O"]]

# Explanation: The only cell is on the boundary, so it cannot be surrounded.

# Example 3

# Input:

# board = [
#     ["O", "O", "X"],
#     ["X", "O", "X"],
#     ["X", "X", "X"]
# ]

# Output:

# [
#     ["O", "O", "X"],
#     ["X", "O", "X"],
#     ["X", "X", "X"]
# ]

# Explanation: Every "O" is connected to a boundary "O", so none are captured.

def solve(board):
    rowlen=len(board)
    columnlen=len(board[0])
    direction=[(-1,0),(1,0),(0,-1),(0,1)]
    def dfs(row,column):
        stack=[(row,column)]
        while stack:
            currow,curcol=stack.pop()
            if board[currow][curcol]!="O":
                continue
            board[currow][curcol]="#"
            for row1,column1 in direction:
                newrow=row1+currow
                newcol=column1+curcol
                if (0<=newrow<rowlen and 0<=newcol<columnlen and board[newrow][newcol]=="O"):
                    stack.append(newrow,newcol)
    for row in range(rowlen):
        if board[row][0]=="O":
            dfs(row,0)
        if board[row][rowlen-1]=="O":
            dfs(row,rowlen-1)
    for column in range(columnlen):
        if board[0][column]=="O":
            dfs(0,column)
        if board[columnlen-1][column]=="O":
            dfs(columnlen-1,column)

    for row in range(rowlen):
        for column in range(columnlen):
            if board[row][column]=="O":
                board[row][column]="X"
            elif board[row][column]=="#":
                board[row][column]="O"
    return board

board = [
    ["X", "X", "X", "X"],
    ["X", "O", "O", "X"],
    ["X", "X", "O", "X"],
    ["X", "O", "X", "X"]
]
print(solve(board))