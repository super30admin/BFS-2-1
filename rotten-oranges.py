class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:

        dirs=[[-1,0],[0,1],[1,0],[0,-1]]
        #step1 build the dirs and count fresh oranges and add all the rotten oragnes in the queue
        q=[]
        fresh=0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]==2:
                    q.append((i,j))
                elif grid[i][j]==1:
                    fresh+=1
        time=0
        if fresh==0:
            return time

        while q:
            size=len(q)
            time+=1
            for i in range(size):
                curr=q.pop(0)
                for dir in dirs:
                    r=curr[0]+dir[0]
                    c=curr[1]+dir[1]
                    if r>=0 and c>=0 and r<len(grid) and c<len(grid[0]) and grid[r][c]==1:
                        grid[r][c]=2
                        q.append((r,c))
                        fresh-=1
                        if fresh==0:
                            return time
        return -1



        