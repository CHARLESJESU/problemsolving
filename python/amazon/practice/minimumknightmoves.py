# 3

# Minimum Knight Moves
# Hard

# Amazon college interview list

# On an infinite chessboard, a knight starts at (0, 0). Given target coordinates (x, y), return the minimum number of knight moves required to reach the target.

# Example
# Input:  x = 5, y = 5
# Output: 4


# Constraints: 0 ≤ x, y ≤ 300.
from collections import deque
class Solution:
    def answer(self,x,y):
        queue=deque([(0,0,0)])
        directions=[(1,2),(-1,-2),(-1,2),(1,-2),(2,1),(2,-1),(-2,1),(-2,-1)]
        visited={(0,0)}
        # minmove=float('inf')
        while queue:
            for _ in range(len(queue)):
                row,column,move=queue.popleft()
                # minmove=min(minmove,move)
                if row==x and column==y:
                    return move
                for nextrow,nextcol in directions:
                    predirow=nextrow+row
                    predicol=nextcol+column
                    if (predirow,predicol) not in visited:
                        visited.add((predirow,predicol))
                        
                        queue.append((predirow,predicol,move+1))
                
        return 0

s=Solution()
print(s.answer(300,300))


