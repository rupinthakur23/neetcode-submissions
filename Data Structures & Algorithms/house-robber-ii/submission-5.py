class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        dp = [0] * (len(nums) + 2)

        def calculateMax(i, j):
            for r in range(j - 1, i - 1, -1):
                dp[r] = max(dp[r + 1], nums[r] + dp[r + 2])
            return dp[i]

        return max(calculateMax(0,len(nums) - 1), calculateMax(1,len(nums)))
        




