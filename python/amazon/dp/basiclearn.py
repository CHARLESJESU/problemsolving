class Solution:
    def __init__(self,n):
        self.dp=[-1] * (n + 1)
    
    def fib(self,n):
        if n<=1:
            return n
        return self.fib(n-1)+self.fib(n-2)
    # # Base cases
    #     if n <= 1:
    #         return n


    #     # Already calculated?
    #     if self.dp[n] != -1:
    #         return self.dp[n]

    #     # Calculate and store
    #     self.dp[n] = self.fib(n - 1) + self.fib(n - 2)

    #     return self.dp[n]

n=20
s=Solution(n)

print(s.fib(n))
