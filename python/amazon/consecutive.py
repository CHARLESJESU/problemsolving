def answer(n):
    n.sort()
    count=1
    maxcount=0
    for i in range(1,len(n)):
        if n[i]-n[i-1]==1:
            count+=1
            maxcount=max(count,maxcount)
        else:
            count=0
    return maxcount

print(answer([9, 1, 4, 7, 3, 2, 6, 8]))

