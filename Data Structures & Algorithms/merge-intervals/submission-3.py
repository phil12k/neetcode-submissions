class Solution:
    def merge(self, vals: List[List[int]]) -> List[List[int]]:

        vals.sort(key=lambda x:x[0])
        res=[vals[0]]

        for i in range(1,len(vals)):
            if res[-1][1] >= vals[i][0]:
                res[-1][0] = min(res[-1][0], vals[i][0])
                res[-1][1] = max(res[-1][1], vals[i][1])
            else:
                res.append(vals[i])
        return res
                