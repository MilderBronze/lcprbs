class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        prefix, suffix = 1, 1
        n = len(nums)
        max_prod = int(-1e9)
        for i in range(0, n):
            if prefix == 0:
                prefix = 1
            if suffix == 0:
                suffix = 1
            
            prefix *= nums[i]
            suffix *= nums[n - 1 - i]
            max_prod = max(max_prod, prefix, suffix)
        
        return max_prod