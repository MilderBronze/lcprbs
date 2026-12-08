class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        global dp
        dp = {}
        return self.fn(nums, target, 0, 0)
    
    def fn(self, nums, target, idx, sum):
        if idx == len(nums) and sum == target:
            return 1
        if idx == len(nums) and sum != target:
            return 0
        if (idx, sum) in dp:
            return dp[(idx, sum)]
        # add curr ele to sum
        way1 = self.fn(nums, target, idx + 1, sum - nums[idx])
        # subtract curr ele from sum 
        way2 = self.fn(nums, target, idx + 1, sum + nums[idx])
        dp[(idx, sum)] = way1 + way2
        return dp[(idx, sum)]