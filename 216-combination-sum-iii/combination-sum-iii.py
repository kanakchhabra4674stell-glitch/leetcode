class Solution:
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        ans=[]
        def f(start,curr,curr_sum):
            if len(curr)==k:
                if curr_sum==n:
                    ans.append(list(curr))
                    return 
            for i in range(start,10):
                if curr_sum+i>n: break
                curr.append(i)
                f(i+1,curr,curr_sum+i)
                curr.pop()
        f(1,[],0)
        return ans