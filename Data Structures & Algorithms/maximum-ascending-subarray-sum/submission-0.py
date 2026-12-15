class Solution:
    def maxAscendingSum(self, nums: List[int]) -> int:
        res = nums[0]
        check=nums[0]

        for i in range(1,len(nums)):
            if nums[i-1]<nums[i]:
                check+=nums[i]
            else:
                check=nums[i]
            #print(i, check, res)
            res = max(res, check)
        return res

            
        