class Solution:
    def rob(self, nums: list[int]) -> int:
        def linear(arr):
            prev1=prev2=0
            for money in arr:
                curr=max(prev1,prev2+money)
                prev2=prev1
                prev1=curr
            return prev1
        n=len(nums)
        if n==1: return nums[0]
        x1=linear(nums[:-1])
        x2=linear(nums[1:])
        return max(x1,x2)