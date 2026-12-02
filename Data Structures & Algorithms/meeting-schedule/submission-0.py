"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key = lambda x : x.start)
        for time in intervals:
            print(f"{time.start},{time.end}")

        for i in range(len(intervals) - 1, -1, -1):
            if i == 0:
                return True
            if intervals[i].start < intervals[i - 1].end:
                return False
        return True