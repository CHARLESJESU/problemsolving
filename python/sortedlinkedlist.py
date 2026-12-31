class Node:
    def __init__(self, val,next=None):
        self.val=val
        self.next=next

class Solution:
    def sort(self,node:Node):
        if not node:
            return None
        current=node
        while current:
            small=current
            nextnode=current.next                                                                                                                                       
            while nextnode:
                if nextnode.val<small.val:
                    small=nextnode
                nextnode=nextnode.next
            current.val,small.val=small.val,current.val
            current=current.next
        return node

n=Node(-1,Node(2,Node(-3,Node(4, Node(-5)))))

s=Solution()

s.sort(n)

while n:
    print(n.val)
    n=n.next