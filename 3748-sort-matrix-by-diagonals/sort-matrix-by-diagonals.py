class Solution:
    def sortMatrix(self, grid: List[List[int]]) -> List[List[int]]:
        n=len(grid)
        for d in range(-(n-1),n):
            arr=[]
            for i in range(n):
                j=i-d
                if 0<=j<n: arr.append(grid[i][j])
            arr.sort(reverse=(d>=0))
            idx=0
            for i in range(n):
                j=i-d
                if 0<=j<n:
                    grid[i][j]=arr[idx]
                    idx+=1
        return grid