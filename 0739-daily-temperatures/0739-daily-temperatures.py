class Solution:
    def dailyTemperatures(self, temp: list[int]) -> list[int]:
        ## monotonic stack
        stk=[]
        ans=[0]*len(temp)
        for i in range(len(temp)-1,-1,-1):
            while stk and stk[-1][0]<=temp[i]:
                stk.pop()
            if stk:
                ans[i]=stk[-1][1]-i
            stk.append((temp[i],i))

        return ans