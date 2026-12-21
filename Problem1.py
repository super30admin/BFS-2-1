# Time Complexity : O(mxn)
# Space Complexity : O(mxn)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Use BFS and initiate the queue with all the rotten oranges (2) and count the fresh oranges.
#          2. At each level in BFS, check for boundaries and fresh orange, if found update it to rotten (2), decrease the fresh count by 1 and append it to the queue.
#          3. After each level is processed, increase the time by one. At the end, if fresh count is 0 return the time else return -1.

class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        dirs = {(1,0), (-1,0), (0,1), (0,-1)}
        ROWS = len(grid)
        COLS = len(grid[0])
        q = deque()
        fresh = 0
        time = 0
        
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    q.append((r, c))
                elif grid[r][c] == 1:
                    fresh += 1

        while q and fresh > 0:
            size = len(q)
            for _ in range(size):
                r, c = q.popleft()
                for dr, dc in dirs:
                    nr = r + dr
                    nc = c + dc
                    if 0 <= nr < ROWS and 0 <= nc < COLS and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        fresh -= 1
                        q.append((nr, nc))
            time += 1
        
        return time if fresh == 0 else -1