# 146. LRU Cache
# Solved
# Medium
# Topics
# premium lock icon
# Companies
# Design a data structure that follows the constraints of a Least Recently Used (LRU) cache.

# Implement the LRUCache class:

# LRUCache(int capacity) Initialize the LRU cache with positive size capacity.
# int get(int key) Return the value of the key if the key exists, otherwise return -1.
# void put(int key, int value) Update the value of the key if the key exists. Otherwise, add the key-value pair to the cache. If the number of keys exceeds the capacity from this operation, evict the least recently used key.
# The functions get and put must each run in O(1) average time complexity.

 

# Example 1:

# Input
# ["LRUCache", "put", "put", "get", "put", "get", "put", "get", "get", "get"]
# [[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]]
# Output
# [null, null, null, 1, null, -1, null, -1, 3, 4]


# Brute force (myself I did)

# class LRUCache:

#     def __init__(self, capacity: int):
#         self.capacity=capacity    
#         self.temp=[]
#         self.tempdict={}
  
#     def get(self, key: int) -> int:
#         if key in self.tempdict:
#             self.temp.remove(key)
#             self.temp.append(key)
#             return self.tempdict[key]

#         else:
#             return -1



        

#     def put(self, key: int, value: int) -> None:
#         if key not in self.tempdict:
#             self.tempdict[key]=value
#             self.temp.append(key)
#         else:
#             self.tempdict[key]=value
#             self.temp.remove(key)
#             self.temp.append(key)
#         if len(self.tempdict)>self.capacity:
#             leastuse=self.temp.pop(0)
#             print(self.tempdict[leastuse])
#             del self.tempdict[leastuse]


class Node:
    def __init__(self,key,value):
        self.key=key
        self.value=value
        self.prev=None
        self.next=None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity=capacity
        self.left,self.right=Node(0,0),Node(0,0)
        self.left.next,self.right.prev=self.right,self.left
        self.tempdict={}
    
    def remove(self,node):
        before=node.prev
        after=node.next
        before.next=after
        after.prev=before
    
    def insert(self,node):
        oldmostrecent=self.right.prev
        oldmostrecent.next=node
        node.prev=oldmostrecent
        node.next=self.right
        self.right.prev=node
        
    def get(self, key: int) -> int:
        if key in self.tempdict:
            node=self.tempdict[key]
            self.remove(node)
            self.insert(node)
            return self.tempdict[key].value

        else:
            return -1



        

    def put(self, key: int, value: int) -> None:
        
        if key not in self.tempdict:
            node=Node(key,value)
            self.tempdict[key]=node
            self.insert(node)
        else:
            node=self.tempdict[key]
            node.value=value
            self.remove(node)
            self.insert(node)
        if len(self.tempdict)>self.capacity:
            leastuse=self.left.next
            self.remove(leastuse)
            del self.tempdict[leastuse.key]
        
