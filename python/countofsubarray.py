
# here I am calculating subsets
def answer(n):
    result=[[]]
    for i in n:
        for exist in range(len(result)):
            result.append(result[exist]+[i])
    print(len(result))
            
    return result
# subarray is a sequential element
def countsubarray(n):
    left=0
    count=0
    for right in range(len(n)):# like factorial 
        count+=right-left+1
    return count

def rotatearray(n,k):
    k=k%len(n)
    result=[]
    for i in range(len(n)-1,len(n)-k-1,-1):
        result.append(n[i])
    for i in range(len(n)-k):
        result.append(n[i])
    return result

def productofeach(n):
    prefix=[0]*len(n)
    prefix[0]=n[0]
    for i in range(1,len(n)):
        prefix[i]=prefix[i-1]*n[i]
   
    return prefix[::-1]

def productinrotated(n):
    result = [1] * len(n)

    prefix = 1
    for i in range(len(n)):
        result[i] = prefix
        prefix *= n[i]
    print(result)

    suffix = 1
    for i in range(len(n) - 1, -1, -1):
        result[i] *= suffix
        suffix *= n[i]

    return result
            




n=[1,2,3,4]
k=10
print(answer(n))
print(countsubarray(n))
print(rotatearray(n,k))
print(productofeach(n))
print(productinrotated(n))


