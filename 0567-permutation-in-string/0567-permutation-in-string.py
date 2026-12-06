class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l, r = 0, len(s1) - 1

        cnt = Counter(s1)
        n = len(s2)
        i = 0

        while l < n and r < n and l <= i < r + 1:
            if s2[i] in cnt:
                if cnt[s2[i]] == 0:
                    cnt[s2[l]] += 1
                    l += 1
                    r += 1
                    continue
                else:
                    cnt[s2[i]] -= 1
                    i += 1
            else:
                while l < i:
                    cnt[s2[l]] += 1
                    l += 1
                i += 1
                l, r = i, i + len(s1) - 1

        if i == r + 1:
            return True
        return False
