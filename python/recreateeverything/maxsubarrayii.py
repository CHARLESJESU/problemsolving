def maxsubarray(ques):
    return answer(ques,0,len(ques)-1)

def answer(ques, left, right):

    # Base condition
    if left == right:
        return ques[left]

    mid = (left + right) // 2

    # Maximum subarray in left half
    left1= answer(ques, left, mid)

    # Maximum subarray in right half
    right1 = answer(ques, mid+1, right)

    leftmax=float('-inf')
    total=0
    for i in range(mid,left-1,-1):
        total+=ques[i]
        leftmax=max(leftmax,total)  
    rightmax=float('-inf')
    total=0
    for i in range(mid+1,right+1):
        total+=ques[i]  
        rightmax=max(rightmax,total)

    crossmax=leftmax+rightmax
    return max(leftmax,max(rightmax,crossmax))

print(maxsubarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))