#Time Complexity : O(m*n)
#Space Complexity : O(m*n)
#Did this code successfully run on Leetcode : Yes
#Any problem you faced while coding this : No
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        q = deque()
        fresh = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    q.append((r,c,0))
                if grid[r][c] == 1:
                    fresh += 1
        
        directions = [(0,1),(0,-1),(1,0),(-1,0)]
        if fresh == 0:
            return 0
        time = 0
        while q:
              r,c,t = q.popleft()
              time = max(time, t)
              for dr,dc in directions:
                  nr = r + dr
                  nc = c + dc
                  if 0<=nr<rows and 0<=nc<cols:
                    if grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        fresh -= 1
                        q.append((nr,nc,t+1))
        return time if fresh == 0 else -1           

                
