class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        stack = []

        for i, val in enumerate(temperatures):

            while stack and val > stack[-1][1]:
                index, temp = stack.pop()
                result[index] = i - index

            stack.append([i, val])
        return result