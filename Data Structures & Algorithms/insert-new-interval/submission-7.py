class Solution:
    def insert(self, vals: list[list[int]], new: list[int]) -> list[list[int]]:
        
       # vals.sort(key=lambda x:x[0])
       # print(vals)
        i = 0
        n = len(vals)
        res=[]

        while i<n and new[0] > vals[i][1]:
            res.append(vals[i])
            i+=1
        
        while i<n and new[1] >= vals[i][0]:
            new[0] = min(new[0],vals[i][0])
            new[1] = max(new[1],vals[i][1])
            i+=1
        
        res.append(new)

        while i<n:
            res.append(vals[i])
            i+=1

        return res