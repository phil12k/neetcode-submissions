class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        top = set()

        for i in range(len(nums)):
            top.add(nums[i])

        new=[]
        freq = {}

        for item in nums:
            freq[item] = freq.get(item,0)+1

        for num in freq:
            new.append((num,freq[num]))
        
        new.sort(key=lambda x:x[1], reverse=True)

        return [item[0] for item in new[:k]]