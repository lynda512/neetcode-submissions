class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if len(nums)==1:
            return nums
        counts={}
        for i in nums:
            counts[i]=counts.get(i,0)+1
        return sorted(counts, key=counts.get, reverse=True)[:k]



        