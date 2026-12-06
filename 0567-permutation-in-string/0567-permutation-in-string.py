class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l, r = 0, len(s1) - 1

        cnt = Counter(s1)
        n = len(s2)
        i = 0

        while l < n and r < n and l <= i < r + 1:
                if s2[i] in cnt:
                    if cnt[s2[i]] == 0:
                        # move the window up 1 position and re-check s2[i]
                        cnt[s2[l]] += 1
                        l += 1
                        r += 1
                        continue  # <-- Fix 1: don't increment i yet
                    else:
                        cnt[s2[i]] -= 1
                        i += 1
                else:
                    while l < i:  # <-- Fix 2: < i (don't add invalid s2[i] to cnt)
                        cnt[s2[l]] += 1
                        l += 1
                    i += 1
                    l, r = i, i + len(s1) - 1  # <-- Fix 3: reset both l and r

        if i == r + 1:  # <-- Fix 4: only True when the full window matched
                return True
        return False