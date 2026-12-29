class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        if len(nums)==1:
            return 0
        for i in range(len(nums)):
            if i==0:
                if nums[0]>nums[1]:
                    return i
            if i==len(nums)-1:
                if nums[i]>nums[i-1]:
                    return i
            if 0<i<len(nums)-1:
                if nums[i]>nums[i+1] and nums[i]>nums[i-1]:
                    return i
