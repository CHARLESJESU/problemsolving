
from collections import deque
def shortpath(grid):
    if grid[0][0]!=0:
        return -1

    queue=deque([((0,0),1)])
    direction=[(1,0),(-1,0),(0,1),(0,-1),(-1,1),(1,-1),(-1,-1),(1,1)]
    rows=len(grid)
    visited=set((0,0))
    columns=len(grid[0])
    
    while queue:
        position,count=queue.popleft()
        print(position)
        row,column=position
        if row==rows-1 and column==columns-1:
            return count
        for r,c in direction:
            newr=row+r
            newc=column+c
            
            if 0<=newr<rows and 0<=newc<columns and grid[newr][newc]==0 and (newr,newc) not in visited:
                
                visited.add((newr,newc))
                queue.append(((newr,newc),count+1))
    return -1
grid = [
    [0, 0, 0],
    [1, 1, 0],
    [1, 1, 0]
]
print(shortpath(grid))