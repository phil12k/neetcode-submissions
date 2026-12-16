class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []

        freq={}

        for num in nums:
            freq[num] = freq.get(num, 0 )+1

        for item in freq:
            res.append((item, freq[item]))

        res.sort(key=lambda  x:x[1] , reverse=True)

        return [item[0] for item in res[:k]]

