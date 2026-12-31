# BFS Problem 2: Nearest Emergency Exit in a Warehouse

# An Amazon warehouse is represented as a grid.

# Each cell contains:

# "." → Open path
# "+" → Blocked location

# An employee is standing at a given entrance position:

# entrance = [entrance_row, entrance_column]

# An exit is any open cell located on the boundary of the warehouse.

# However, the employee’s starting position must not be considered an exit, even if it is on the boundary.

# During one step, the employee can move:

# Up, Down, Left, or Right

# The employee cannot:

# Move diagonally
# Move through blocked cells
# Move outside the warehouse

# Return the minimum number of steps required to reach the nearest exit.

# If no exit can be reached, return -1.

# Function description

# Complete the function:

# def nearestWarehouseExit(warehouse, entrance):
# Parameters
# warehouse: a two-dimensional grid containing "." and "+"
# entrance: a list containing [entrance_row, entrance_column]
# Return value
# int: minimum number of steps to the nearest exit, or -1
# Example 1

# Input:

# warehouse = [
#     ["+", "+", ".", "+"],
#     [".", ".", ".", "+"],
#     ["+", "+", "+", "."]
# ]

# entrance = [1, 2]

# Output:

# 1

# Explanation:

# The employee starts at:

# (1, 2)

# The open cell directly above it is:

# (0, 2)

# This cell is on the boundary, so it is an exit.

# Only one movement is required:

# (1, 2) → (0, 2)

# Therefore, the output is 1.

# Example 2

# Input:

# warehouse = [
#     ["+", "+", "+"],
#     [".", ".", "."],
#     ["+", "+", "+"]
# ]

# entrance = [1, 0]

# Output:

# 2

# Explanation:

# The entrance (1, 0) is on the boundary, but it cannot be treated as an exit.

# The employee can move:

# (1, 0) → (1, 1) → (1, 2)

# The cell (1, 2) is an open boundary cell.

# Therefore, the minimum number of steps is 2.

# Example 3

# Input:

# warehouse = [
#     ["+", "+", "+"],
#     [".", ".", "+"],
#     ["+", "+", "+"]
# ]

# entrance = [1, 0]

# Output:

# -1

# Explanation:

# The entrance itself cannot be considered an exit.

# The employee can move to (1, 1), but all other paths are blocked.

# Therefore, no exit can be reached.

from collections import deque

def nearestWarehouseExit(warehouse, entrance):
    rows=len(warehouse)
    cols=len(warehouse[0])
    direction=[(1,0),(-1,0),(0,1),(0,-1)]
    visited={(entrance[0],entrance[1])}
    queue=deque([(entrance[0],entrance[1],0)])
    while queue:
        row,column,move=queue.popleft()
        for r,c in direction:
            newr=r+row
            newc=c+column
            if 0<=newr<rows and 0<=newc<cols and warehouse[newr][newc]=='.' and (newr,newc) not in visited:
                if newr==0 or newr==rows-1 or newc==0 or newc==cols-1:
                    return move+1
                visited.add((newr,newc))
                queue.append((newr,newc,move+1))
    return -1



warehouse = [
    [".", "+", "."],
    [".", ".", "."],
    ["+", ".", "+"]
]

entrance = [1, 1]

print(nearestWarehouseExit(warehouse,entrance))