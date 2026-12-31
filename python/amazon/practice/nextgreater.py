def nextgreater(arr):
    
    # for i in range(len(arr)-1):
    #     nextmax=arr[i]
    #     for j in range(i+1,len(arr)):

    #         if arr[j]>=nextmax:
    #             nextmax=arr[j]
    #             break
    #     arr[i]=nextmax
    # return arr
    stack=[]
    for i in range(len(arr)):
        while stack and arr[stack[-1]]<arr[i]:
            print(arr[i])
            arr[stack.pop()]=arr[i]
        stack.append(i)
    return arr

print(nextgreater([4,5,2,6]))






