class Solution:
    def merge(self, i: List[List[int]]) -> List[List[int]]:

        i.sort(key=lambda x:x[0])
        res=[i[0]]

        for j in range(1,len(i)):
            if i[j][0]<= res[-1][1]:
                res[-1][1]=max(res[-1][1],i[j][1])
            else:
                res.append(i[j])
        return res


