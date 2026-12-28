class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        resultList = []

        def backtracking(i):
            if i == len(nums):
                return [[]]
            
            perms = backtracking(i + 1)
            permList = []

            for perm in perms:
                for j in range(len(perm) + 1):
                    permCopy = perm.copy()
                    permCopy.insert(j, nums[i])
                    permList.append(permCopy)
            
            return permList
        return backtracking(0)
