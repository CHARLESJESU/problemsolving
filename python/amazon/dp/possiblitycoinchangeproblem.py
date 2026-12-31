class Solution:
    def __init__(self,r,c):
        self.dp=[[0 for _ in range(c+1)] for _ in range(r)]
    def answer(self,coins,amount):
        for i in range(len(coins)):
            self.dp[i][0]=1

        for j in range(amount+1):
            if j%coins[0]==0:
                self.dp[0][j]=1
            else:
                self.dp[0][j]=0

        for i in range(1,len(coins)):
            for j in range(1,amount+1):
                if coins[i]<=j:
                    self.dp[i][j]+=(self.dp[i-1][j]+self.dp[i][j-coins[i]])
                else:
                    self.dp[i][j]+=self.dp[i-1][j]

        return self.dp[len(coins)-1][amount]
coins=[1,2,5,10]
amount=10
s=Solution(len(coins),amount)
print(s.answer(coins,amount))