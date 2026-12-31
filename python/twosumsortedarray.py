def answer(n1,n2):
    left,right=0,0
    result=[]
    while left<len(n1) and right<len(n2):
        if n1[left]>n2[right]:
            result.append(n2[right])
            right+=1
        else:
            result.append(n1[left])
            left+=1
    while right<len(n2):
        result.append(n2[right])
        right+=1
    while left<len(n1):
        result.append(n1[left])
        left+=1
    return result
            

n1=[2,4,5]
n2=[1,3]
print(answer(n1,n2))