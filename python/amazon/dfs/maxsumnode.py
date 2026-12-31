class Solution:
    def __init__(self,value,left=None,right=None):
        self.value=value
        self.left=left
        self.right=right

    def display(self,root):
        if root is None:
            return None
        print(root.value)
        left=self.display(root.left)
        right=self.display(root.right)
        
            
    def solution(self,root):
        maxsum=0
        def answer(root):
            nonlocal maxsum
            if root is None:
                return 0
            left=answer(root.left)
            right=answer(root.right)
            total=root.value+left+right
            maxsum=max(maxsum,total)
            return total
        answer(root)
        return maxsum

s=Solution(1)
s.left=Solution(2)
s.right=Solution(3)
s.display(s)
print(s.solution(s))