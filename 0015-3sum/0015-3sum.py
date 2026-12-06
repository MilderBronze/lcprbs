class Solution:
    def threeSum(self, arr: list[int]) -> list[list[int]]:
        ans = set()
        arr.sort()
        n = len(arr)
        for i in range(0, n - 2):
            target = -arr[i]
            l = i + 1
            r = n - 1
            while (l < r):
                if arr[l] + arr[r] == target:
                    ans.add((arr[i], arr[l], arr[r]))
                    l += 1
                    r -= 1
                    continue
                if arr[l] + arr[r] < target:
                    l += 1
                else:
                    r -= 1

        return list(ans)
