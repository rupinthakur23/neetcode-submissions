class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        currList, resultList = [], []

        def backtracking(i, total):
            if total == target:
                resultList.append(currList.copy())
                return

            if total > target:
                return
            
            for j in range(i, len(nums)):
                currList.append(nums[j])
                backtracking(j, nums[j] + total)
                currList.pop()
        
        backtracking(0,0)
        return resultList