import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        count = {}
        freqs = [[] for _ in range(len(nums)+1)]
        for num in nums:
            count[num] = 1 + count.get(num,0)

        for val, frq in count.items():
            freqs[frq].append(val) 
       
        res = []
        for i in range(len(freqs)-1, 0, -1):
            li = freqs[i]
            for v in li:
                res.append(v)

                if len(res) == k:
                    return res

     


