class Node:
    def __init__(self,val,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right

class MaxNonadjsum:

    def answer(self,root):
        withsum=0
        withoutsum=0
        dptemp={}
        def smallrecursive(root:Node):
            nonlocal withsum,withoutsum



            if root is None:
                return 0,0
            if root in dptemp:
                return dptemp[root]
            leftwith,leftwithout=smallrecursive(root.left)
            rightwith,rightwithout=smallrecursive(root.right)
            withsum=(root.val+leftwithout+rightwithout)
            withoutsum = max(leftwith, leftwithout) + max(rightwith, rightwithout)

            dptemp[root]=(withsum,withoutsum)
            return dptemp[root]
        return max(smallrecursive(root))
l=Node(3)
l.left=Node(2)
l.right=Node(3)
l.left.right=Node(3)
l.right.right=Node(1)
s=MaxNonadjsum()
an=s.answer(l)
print(an)




            

            


