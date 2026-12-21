class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)

        def sift_down(i, size):
            while True:
                largest = i
                left = 2 * i + 1
                right = 2 * i + 2
                if left < size and nums[left] > nums[largest]:
                    largest = left
                if right < size and nums[right] > nums[largest]:
                    largest = right
                if largest == i:
                    return
                nums[i], nums[largest] = nums[largest], nums[i]
                i = largest

# 1. Build a max heap from the last parent
        for i in range(n // 2 - 1, -1, -1):
            sift_down(i, n)

# 2. Move the max to the end, then repair
        for end in range(n - 1, 0, -1):
            nums[0], nums[end] = nums[end], nums[0]
            sift_down(0, end)