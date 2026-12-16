"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, vals : List[Interval]) -> bool:

        vals.sort(key=lambda x:x.start)

        for i in range(1,len(vals)):
            if vals[i].start<vals[i-1].end:
                return False
        
        return True

        
                
        