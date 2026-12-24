class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        subset, currset = [], []

        def backtracking(i):
            if i == len(nums):
                subset.append(currset.copy())
                return         
            currset.append(nums[i])
            backtracking(i + 1)
            currset.remove(nums[i])
            backtracking(i + 1)

        backtracking(0)
        return subset
