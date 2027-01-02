class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        resultList, currentList = [], []
        countMap = defaultdict(int)

        for num in nums:
            countMap[num] +=1

        def backtracking(i):
            if i == len(nums):
                resultList.append(currentList.copy())
                return
            
            for j in countMap.keys():
                if countMap[j] > 0:
                    currentList.append(j)
                    countMap[j] -=1
                    backtracking(i + 1)
                    currentList.pop()
                    countMap[j] +=1

        backtracking(0)
        return resultList