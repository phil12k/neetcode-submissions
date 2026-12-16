class Solution:
    def insert(self, vals: list[list[int]], newvals: list[int]) -> list[list[int]]:
        
        res=[]
        i = 0
        n = len(vals)

        while i<n and vals[i][1]<newvals[0]:
            res.append(vals[i])
            i+=1
        
        

        while i<n and vals[i][0]<=newvals[1]:
            newvals[0] = min(vals[i][0],newvals[0])
            newvals[1] = max(vals[i][1],newvals[1])
            i+=1
        
        res.append(newvals)

        while i < n:
            res.append(vals[i])
            i+=1

        return res
 
        

