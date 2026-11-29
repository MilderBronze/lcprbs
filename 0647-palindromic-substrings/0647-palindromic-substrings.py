class Solution:
    def countSubstrings(self, s: str) -> int:
        # expand around center
        n = len(s)
        ans = 0
        for i in range(0, n):
            ans += self.fn(s, i, i, n)
            ans += self.fn(s, i, i + 1, n)
        return ans
    
    def fn(self, s, i, j, n):
        ans = 0
        while (i >= 0 and j < n and s[i] == s[j]):
            i -= 1
            j += 1
            ans += 1
        return ans