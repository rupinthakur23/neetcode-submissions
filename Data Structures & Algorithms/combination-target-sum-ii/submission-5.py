class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        subset, currset = [], []

        def backtracking(i, total):
            if target == total:
                subset.append(currset.copy())
                return
            
            if total > target:
                return
            
            for j in range(i, len(candidates)):
                if j > i and candidates[j] == candidates[j - 1]:
                    continue

                currset.append(candidates[j])
                backtracking(j + 1, total + candidates[j])
                currset.pop()

        backtracking(0, 0)
        return subset