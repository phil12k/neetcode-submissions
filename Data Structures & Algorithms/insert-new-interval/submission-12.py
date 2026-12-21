class Solution:
    def insert(self, vals: list[list[int]], new: list[int]) -> list[list[int]]:

        i=0
        n=len(vals)
        res=[]

        while i<n and vals[i][1]<new[0]:
            res.append(vals[i])
            i+=1

        while i<n and vals[i][0]<=new[1]:
            new[0]= min(vals[i][0], new[0])
            new[1]= max(vals[i][1], new[1])
            i+=1

        res.append(new)

        while i<n:
            res.append(vals[i])
            i+=1
        
        return res
        
        

