class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans = []

        if 1000 < len(nums) or len(nums)  < 1 :
            return ans 
        ans = nums.copy()
        for i in range(len(nums)):

            if 1000 < nums[i] or  nums[i]< 1:
                return ans
            ans.append(nums[i])
        return ans
