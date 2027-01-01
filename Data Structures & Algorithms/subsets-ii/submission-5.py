class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        resultList, currList = [], []
        nums.sort()

        def backtracking(i):
            if i == len(nums):
                resultList.append(currList.copy())
                return
            currList.append(nums[i])
            backtracking(i + 1)
            currList.pop()

            while (i + 1) < len(nums) and nums[i] == nums[i + 1]:
                i +=1
            
            backtracking(i + 1)
        

        backtracking(0)
        return resultList