"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        start = sorted([i.start for i in intervals])
        end = sorted([i.end for i in intervals])
        b, e = 0, 0
        result, count = 0,0

        while b < len(start):
            if start[b] < end[e]:
                count +=1
                result = max(result,count)
                b +=1
            else:
                count -=1
                e +=1
        return result