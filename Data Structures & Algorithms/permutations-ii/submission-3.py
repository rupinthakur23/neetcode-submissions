class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        storeMap = defaultdict(int)

        for num in nums:
            storeMap[num] +=1
        
        resultList, currList = [], []

        def backtracking(i):

            if i == len(nums):
                resultList.append(currList.copy())
                return
            for j in storeMap:
                if storeMap[j] > 0:
                    currList.append(j)
                    storeMap[j] -=1

                    backtracking(i + 1)
                    currList.pop()
                    storeMap[j] +=1
            

        backtracking(0)
        return resultList