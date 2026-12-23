class Solution:
    def eraseOverlapIntervals(self, vals: List[List[int]]) -> int:

        vals.sort(key=lambda x:x[1])
        c = 0
        prev= float('-inf')

        for start, end in vals:
            if prev>start:
                c+=1
            else:
                prev=end

        return c
            




