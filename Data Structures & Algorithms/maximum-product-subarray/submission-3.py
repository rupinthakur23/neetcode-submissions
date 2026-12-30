class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        currMax, currMin = 1, 1
        result = nums[0]

        for num in nums:
            temp = currMax
            currMax = max(num, currMax * num, currMin * num)
            currMin = min(num, temp * num, currMin * num)
            result = max(result,currMax)
        return result