class Solution:
    def merge(self, vals: List[List[int]]) -> List[List[int]]:

        vals.sort(key=lambda x:x[0])
        res = [vals[0]]

        for i in range(1,len(vals)):
            if  res[-1][1]>=vals[i][0]:
                res[-1][1] = max(vals[i][1], res[-1][1])
            else:
                res.append(vals[i])
        return res

    
