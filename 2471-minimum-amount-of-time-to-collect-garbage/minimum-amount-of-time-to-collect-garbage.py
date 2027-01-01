class Solution:
    def garbageCollection(self, garbage: list[str], travel: list[int]) -> int:
        total=0
        for g in ['M','P','G']:
            last=0
            for i in range(len(garbage)):
                count=garbage[i].count(g)
                total+=count
                if count>0: last=i
            total+=sum(travel[:last])
        return total