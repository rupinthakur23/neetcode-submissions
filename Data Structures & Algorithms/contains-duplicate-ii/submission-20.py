class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        container = set()
        left, right = 0, 0

        while right < len(nums):
            if (right - left) > k:    
                container.remove(nums[left])
                left +=1

            if nums[right] in container:
                return True
        
            container.add(nums[right])
            right +=1
        return False
        
