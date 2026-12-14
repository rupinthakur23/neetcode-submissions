class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        left, right = 0,0
        result = float('inf')
        total = 0

        while right < len(nums):
            total += nums[right]

            while total >= target:
                result = min(right - left + 1, result)
                total -= nums[left]
                left +=1
            
            right +=1
        
        return 0 if result == float('inf') else result
