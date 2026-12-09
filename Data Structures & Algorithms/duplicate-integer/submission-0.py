class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
       

        if pow(10,5) < len(nums) or len(nums)  < 0 :
            return False  
     
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False
        