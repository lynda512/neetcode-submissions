class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        result=[]
        if len(nums)<=1:
            return nums
        else:
            mid=len(nums)//2
            left=self.sortArray(nums[:mid])
            right=self.sortArray(nums[mid:])
            i=0
            j=0
            while j<len(right) and  i<len(left) :
                if left[i]>=right[j]:
                    result.append(right[j])
                    j+= 1
                else:
                    result.append(left[i])
                    i+= 1
            result.extend(right[j:]) 
            result.extend(left[i:])


        return result


            

        