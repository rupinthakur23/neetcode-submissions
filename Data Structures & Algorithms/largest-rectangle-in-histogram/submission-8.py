class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        result = 0
        stack = []

        for i, height in enumerate(heights):
            newIndex = i
            while stack and stack[-1][1] > height:
                oldIndex, oldHeight = stack.pop()
                result = max(result, (i - oldIndex) * oldHeight )
                newIndex = oldIndex

            stack.append([newIndex, height])

        for i, height in stack:
            val = (len(heights) - i) * height
            result = max(result, val)
        return result
