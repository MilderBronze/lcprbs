class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        l = 0
        n = len(nums)
        arr = [[nums[i], i] for i in range(n)]
        arr.sort(key=lambda x:x[0])

        r = len(arr) - 1
        while l < r:
            if arr[l][0] + arr[r][0] == target:
                return [arr[l][1], arr[r][1]]
            elif arr[l][0] + arr[r][0] > target:
                r -= 1
            else:
                l += 1
        