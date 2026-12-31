# You must distribute candies according to these rules:

# Every child must receive at least one candy.
# A child with a higher rating than an adjacent child must receive more candies than that adjacent child.

# Return the minimum total number of candies required.

def answer(a):
    templist=[1]*len(a)
    for i in range(1,len(a)):
        if a[i]>a[i-1]:
            templist[i]=templist[i-1]+1 # 1,2,1

    for i in range(len(a)-2,-1,-1):
        if a[i+1]<a[i]:
            templist[i]=max(templist[i], templist[i+1]+1)

    return sum(templist)
print(answer([1,2,2]))