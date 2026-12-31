# BFS Problem: Contaminated Packages in a Warehouse

# An Amazon warehouse stores packages in a rectangular grid.

# Each cell contains one of the following values:

# 0 → Empty location
# 1 → Safe package
# 2 → Contaminated package

# Every minute, a contaminated package contaminates all directly adjacent safe packages in four directions:

# Up, Down, Left, Right

# Diagonal packages are not affected.

# Return the minimum number of minutes required to contaminate all safe packages.

# If it is impossible to contaminate every safe package, return -1.

# Function description

# Complete the function:

# def minimumContaminationTime(warehouse):
# Parameter
# int warehouse[rows][columns]: the warehouse grid
# Return value
# int: minimum number of minutes required, or -1 if impossible
# Example 1

# Input:

# warehouse = [
#     [2, 1, 1],
#     [1, 1, 0],
#     [0, 1, 1]
# ]

# Output:

# 4

# Explanation:

# Initial state:

# 2 1 1
# 1 1 0
# 0 1 1

# After minute 1:

# 2 2 1
# 2 1 0
# 0 1 1

# After minute 2:

# 2 2 2
# 2 2 0
# 0 1 1

# After minute 3:

# 2 2 2
# 2 2 0
# 0 2 1

# After minute 4:

# 2 2 2
# 2 2 0
# 0 2 2

# All safe packages become contaminated after 4 minutes.

from collections import deque

class Solutions:

#brute force approach

    # def bfs(self,root):
    #     rows=len(root)
    #     columns=len(root[0])
    #     safe_package=0
    #     for i in range(rows):
    #         for j in range(columns):
    #             if root[i][j]==1:
    #                 safe_package+=1
    #     if safe_package==0:
    #         return -1

    #     direction=[(-1,0),(1,0),(0,-1),(0,1)]
    #     minute=0
    #     while safe_package>0:
    #         safe_packageset=set()
    #         for row in range(rows):
    #             for column in range(columns):
    #                 for row_find,column_find in direction:
    #                     new_row=row+row_find
    #                     new_column=column+column_find
    #                     if (0<=new_row<rows and 0<=new_column<columns and root[new_row][new_column]==1):
    #                         safe_packageset.add(new_row,new_column)
    #         if not safe_packageset:
    #             return -1
    #         for row,column in safe_packageset:
    #             root[row][column]=2
    #             safe_package-=1
    #         minute+=1
    #     return minute

    def bfs(self,root):
        rows=len(root)
        columns=len(root[0])
        safe_package=0
        for i in range(rows):
            for j in range(columns):
                if root[i][j]==1:
                    safe_package+=1
                elif root[i][j]==2:
                    queue.append((i,j,0))
        if safe_package==0:
            return -1
        queue=deque()
        direction=[(-1,0),(1,0),(0,-1),(0,1)]
        minute=0
        while queue:
            row,column,current_minute=queue.popleft()
            minute=max(current_minute,minute)
            for row_find,column_find in direction:
                new_row=row+row_find
                new_column=column+column_find
                if (0<=new_row<rows and 0<=new_column<columns and root[new_row][new_column]==1):
                            root[new_row][new_column]=2
                            safe_package-=1
                            queue.append((new_row,new_column,current_minute+1))
        
        if safe_package>0:
             return -1
        
        return minute



