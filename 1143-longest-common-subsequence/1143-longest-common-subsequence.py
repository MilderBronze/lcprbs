dp = []
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        global dp
        m, n = len(text1), len(text2)
        dp = [[-1 for _ in range(n)] for _ in range(m)]
        ans = self.fn(text1, text2, m - 1, n - 1)
        print(dp[0][0])
        return ans
    
    def fn(self, text1, text2, i, j):
        if i < 0 or j < 0:
            return 0
        if dp[i][j] != -1:
            return dp[i][j]
        if text1[i] == text2[j]:
            dp[i][j] = 1 + self.fn(text1, text2, i - 1, j - 1)
        else:
            dp[i][j] = max(self.fn(text1, text2, i - 1, j), self.fn(text1, text2, i, j - 1))
        return dp[i][j]

