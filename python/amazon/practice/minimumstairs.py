def answer(cost):
    dp=[0]*len(cost)
    dp[0]=cost[0]
    dp[1]=cost[1]
    for i in range(2,len(cost)):
        dp[i]=cost[i]+min(dp[i-1],dp[i-2])
        print(dp[i])
    return min(dp[len(cost)-1],dp[len(cost)-2])

print(answer([1,100,1,1,1,100,1,1,100,1]))