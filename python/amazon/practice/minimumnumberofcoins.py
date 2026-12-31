def answer(coins,amount):
    r=len(coins)
    c=amount
    dp=[[0 for _ in range(c+1)] for i in range(r)]
    for i in range(r):
        dp[i][0]=0

    for j in range(c+1):
        if j%coins[0]==0:
            dp[0][j]=j//coins[0]
        else:
            dp[0][j]=c+1

    for i in range(1,r):
        for j in range(1,c+1):
            if coins[i]>j:
                dp[i][j]=dp[i-1][j]
            else:
                including=1+dp[i][j-coins[i]]
                excluding=dp[i-1][j]
                dp[i][j]=min(including,excluding)
    return dp[len(coins)-1][c] if dp[len(coins)-1][c]<amount else -1

print(answer([1,2,5],11))