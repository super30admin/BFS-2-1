#Problem 1

# Initialize a queue with positions of all rotten oranges.
# Count total number of fresh oranges.
# While the queue is not empty and fresh oranges exist:
#       Process all nodes in the queue (one BFS level).
#       For each rotten orange:
#           Check its 4 neighbors.
#           If a neighbor is fresh:
#               Make it rotten.
#               Decrease fresh count.
#               Add it to the queue.
#           Increment time by 1.
# If fresh count becomes 0, return time. Otherwise return -1.


#T: O(m*n)
#S: O(m*n), Where m is the number of rows and n is the number of columns in the grid.

class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        fresh = 0
        q = deque()
        time = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    fresh += 1
                if grid[r][c] == 2:
                    q.append([r, c])

        def bfs(row, col):
            nonlocal fresh
            if (row < 0 or col < 0 or row >= rows or col >= cols or grid[row][col] != 1):
                return

            grid[row][col] = 2
            q.append([row, col])
            fresh -= 1

        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        while q and fresh > 0:
            for i in range(len(q)):
                r, c = q.popleft()
                for dr, dc in directions:
                    row, col = r + dr, c + dc
                    bfs(row, col)
            time += 1

        return time if fresh == 0 else -1