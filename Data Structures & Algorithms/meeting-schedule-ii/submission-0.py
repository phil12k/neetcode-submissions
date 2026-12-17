"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, vals: List[Interval]) -> int:

        vals.sort(key=lambda x:x.start)
        heap=[]

        for meeting in vals:
            if heap and heap[0]<= meeting.start:
                heapq.heappop(heap)

            heapq.heappush(heap,meeting.end)
            
        return len(heap)


        