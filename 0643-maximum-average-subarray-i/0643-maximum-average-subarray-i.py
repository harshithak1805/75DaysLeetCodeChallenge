class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        w=nums[0]
        maxi=w
        for i in range(1,k):
            w+=nums[i]
        maxi=max(maxi,w)
        for j in range(k,len(nums)):
            w-=nums[j-k]
            w+=nums[j]
            maxi=max(maxi,w)
        return maxi/k