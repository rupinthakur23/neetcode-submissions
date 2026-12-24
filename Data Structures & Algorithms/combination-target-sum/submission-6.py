class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        subset, currset = [], []

        def backtracking(i, total):
            if target == total:
                subset.append(currset.copy())
                return      
            if total > target:
                return
            
            for j in range(i, len(nums)):
                total += nums[j]
                currset.append(nums[j])
                backtracking(j, total)
                total -= nums[j]
                currset.pop()

        backtracking(0, 0)
        return subset
        