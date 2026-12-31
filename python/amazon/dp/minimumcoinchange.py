class Solution:
    def __init__(self,r,c):
        self.dp=[[0 for _ in range(c+1)] for _ in range(r)]

    def answer(self,coins,amount):
        for i in range(len(coins)):
            self.dp[i][0]=0
        for j in range(amount+1):
            if j%coins[0]==0:
                self.dp[0][j]=(j//coins[0])
            else:
                self.dp[0][j]=amount+1

        for i in range(1,len(coins)):
            for j in range(1,amount+1):
                if j<coins[i]:
                    self.dp[i][j]+=self.dp[i-1][j]
                else:
                    including=1+self.dp[i][j-coins[i]]
                    excluding=self.dp[i-1][j]
                    self.dp[i][j]+=min(including,excluding)

        return -1 if self.dp[len(coins)-1][amount]>amount else self.dp[len(coins)-1][amount]

coins=[2,5]
amount=3
s=Solution(len(coins),amount)
print(s.answer(coins,amount))