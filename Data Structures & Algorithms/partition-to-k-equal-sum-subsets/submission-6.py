class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        total = sum(nums)
        if (total % k) != 0:
            return False
        
        length = total // k
        visited = [False] * len(nums)
        nums.sort(reverse = True)

        def backtracking(i, k, totalSum):
            if k == 0:
                return True
            
            if totalSum == length:
                return backtracking(0, k - 1, 0)
            
            for j in range(i, len(nums)):
                if visited[j] or (totalSum + nums[j]) > length:
                    continue
                
                visited[j] = True
                if backtracking(j + 1, k, totalSum + nums[j]):
                    return True
                visited[j] = False

                if totalSum == 0:
                    break
            return False

        return backtracking(0, k, 0)