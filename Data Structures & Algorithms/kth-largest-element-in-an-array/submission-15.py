import random
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        k = len(nums) - k

        def quickSelect(left, right):
            pivot = random.randint(left, right)
            nums[pivot], nums[right] = nums[right], nums[pivot]
            start, swap = left, left

            while start < right:
                if nums[right] > nums[start]:
                    nums[swap], nums[start] = nums[start], nums[swap]
                    swap +=1
                start +=1
            nums[swap], nums[right] = nums[right], nums[swap]

            if swap == k:
                return nums[swap]
            elif swap > k:
                return quickSelect(left, swap - 1)
            else:
                return quickSelect(swap + 1, right)

        return quickSelect(0, len(nums) - 1)
        