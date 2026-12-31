# linear recursion
# def learn1(i):
#     #base condition
#     if i>3:
#         return
#     print("hi")
#     learn1(i+1)# depth
# # backtracking
#     print(" hello ")

# learn1(0)

# time complexity O(n)

#Binary recursion

# arr=[1,2,3,4]

# def combination(arr):
#     result=[]
#     def recur(arr,index,curr):
#         #base condition
#         if len(curr)==3:
#             result.append(curr.copy())
#             return
#         if index>len(arr)-1:
#             return
#         curr.append(arr[index])
#         recur(arr,index+1,curr)
#         if curr:
#             curr.pop()
#         recur(arr,index+1,curr)
#     recur(arr,0,[])
#     return result

# print(combination(arr))

# iteration recursion

arr=[1,2,3,4]

def combination(arr):
    result = []

    def recur(index, curr):
        if len(curr) == 3:  
            result.append(curr.copy())
            return
        if index>len(arr)-1:
            return 
        for i in range(len(arr)):
            if arr[i] not in curr:
                curr.append(arr[i])
                recur(i,curr)
                curr.pop()
            

    recur(0, [])
    return result

print(combination(arr))
