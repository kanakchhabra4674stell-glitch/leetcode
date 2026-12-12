class Solution:
    def numTrees(self, n: int) -> int:
        arr=[0]*(n+1)
        arr[0]=arr[1]=1
        for node in range(2,n+1):
            for root in range(1,node+1):
                left=root-1
                right=node-root
                arr[node]+=arr[left]*arr[right]
        return arr[n]