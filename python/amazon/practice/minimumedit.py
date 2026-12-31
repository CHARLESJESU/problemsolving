# 3. Hard — Minimum Operations to Correct a Product Code
# Scenario
# Amazon stores an entered product code and the correct product code.
# You may perform these operations on the entered code:
# - Insert one character.
# - Delete one character.
# - Replace one character.
# Each operation costs 1.
# Return the minimum number of operations required to convert the entered code into the correct code.
# Function
# def minimumCodeOperations(word1, word2):


# Examples
# Input:
# word1 = "horse"
# word2 = "ros"

# Output: 3

# Explanation:
# horse → rorse
# rorse → rose
# rose → ros

# Input:
# word1 = "intention"
# word2 = "execution"

# Output: 5

# Input:
# word1 = "amazon"
# word2 = "amazon"

# Output: 0

# Input:
# word1 = ""
# word2 = "abc"

# Output: 3

# Constraints
# 0 <= len(word1), len(word2) <= 500
# Both strings contain lowercase English letters.

# Starter code
# def minimumCodeOperations(word1, word2):    # Write your code here    pass


# Similar to: LeetCode 72 — Edit Distance

def answer(word1, word2):
    m=len(word1)
    n=len(word2)
    dp=[[0 for _ in range(n+1)] for i in range(m+1)]
    for i in range(m+1):
        dp[i][0]=i
    for j in range(n+1):
        dp[0][j]=j
    for i in range(1,m+1):
        for j in range(1,n+1):
            if word1[i-1]==word2[j-1]:
                dp[i][j]=dp[i-1][j-1]
            else:
                dp[i][j]=1+min(dp[i-1][j],dp[i][j-1],dp[i-1][j-1])
    return dp[m][n]
        



print(answer("intention","execution"))