class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        return max(self.robHelper(nums[:n - 1]), self.robHelper(nums[1:]))
    
    def robHelper(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        d, d[1] = [nums[0]] * n, max(nums[0], nums[1])
        for i in range(2, n):
            d[i] = max(d[i - 1], d[i - 2] + nums[i])
        return max(d[n - 1], d[n - 2])