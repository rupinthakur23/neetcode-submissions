class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        total = sum(nums)

        if (total % k) != 0:
            return False
        target = total // k
        visited = [False] * len(nums)
        nums.sort(reverse = True)

        def backtracking(i, k, total):
            if k == 0:
                return True
            
            if total == target:
                return backtracking(0, k -1, 0)
            
            for j in range(i, len(nums)):
                if visited[j] or total + nums[j] > target:
                    continue
                
                visited[j] = True

                if backtracking(j + 1, k,total + nums[j]):
                    return True
                
                visited[j] = False
                if total == 0:
                    break
            return False

        return backtracking(0, k, 0)
        