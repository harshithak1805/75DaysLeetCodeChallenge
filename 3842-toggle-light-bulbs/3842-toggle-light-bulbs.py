class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        d=Counter(bulbs)
        res=[]
        for i in d:
            if d[i]%2!=0:
                res.append(i)
        return sorted(res)
            