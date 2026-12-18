class Solution:
    def eraseOverlapIntervals(self, vals: List[List[int]]) -> int:

        prev_end = float('-inf')
        vals.sort(key=lambda x:x[1])
        c=0

        for start, end in vals:
            if prev_end > start:
                c+=1
            else:
                prev_end = end

        return c