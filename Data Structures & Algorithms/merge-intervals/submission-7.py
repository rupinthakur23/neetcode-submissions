class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda t: t[0])
        result = []

        result.append(intervals[0])

        for i in range(1, len(intervals)):
            
            if intervals[i][0] <= result[-1][1]:
                oldIntreval = result.pop()
                result.append([min(oldIntreval[0], intervals[i][0]), max(oldIntreval[1], intervals[i][1])])
            else:
                result.append([intervals[i][0], intervals[i][1]])

        return result