class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        queue = deque()
        left, right = 0, 0
        result = []

        while right < len(nums):

            while queue and nums[right] > nums[queue[-1]]:
                queue.pop()
            
            queue.append(right)

            if (right - left + 1) == k:
                result.append(nums[queue[0]])
                if queue[0] == left:
                    queue.popleft()
                left +=1

            right +=1
        return result
