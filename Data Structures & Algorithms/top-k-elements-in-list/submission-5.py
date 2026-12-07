import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        sorted_by_freq = []
        heapq.heapify(sorted_by_freq)  

        heapq.heapify(nums)
        
        while nums:
            cur = heapq.heappop(nums)
            nxt = None
            if nums:
                nxt = nums[0]
            frq = 1
            
            while cur == nxt :
                heapq.heappop(nums)
                frq+=1
                if not nums:
                    break
                nxt = nums[0] 
                
            if len(sorted_by_freq) == k:
                heapq.heappushpop(sorted_by_freq,(frq,cur))
            else: 
                heapq.heappush(sorted_by_freq,(frq,cur))
            frq = 0

        return [val[1] for val in sorted_by_freq]


