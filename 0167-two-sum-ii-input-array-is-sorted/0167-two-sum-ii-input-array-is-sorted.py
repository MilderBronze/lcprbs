class Solution:
    def twoSum(self, arr: list[int], target: int) -> list[int]:
        n = len(arr)
        l, r = 0, n - 1
        while l < r:
            if arr[l] + arr[r] == target:
                return [l + 1, r + 1]
            if arr[l] + arr[r] < target:
                l += 1
            else:
                r -= 1
        