#PACIFIC ATLANTIC WATER FLOW 

from collections import deque
from typing import List
class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        # Get grid dimensions
        m = len(heights)
        n = len(heights[0])

        # Create visited arrays for both oceans
        pacific = [[False] * n for _ in range(m)]
        atlantic = [[False] * n for _ in range(m)]

        # BFS function
        def bfs(queue, visited):

            while queue:

                # Get current cell
                row, col = queue.popleft()

                # Explore four directions
                for r, c in [(row, col - 1), (row, col + 1),
                             (row - 1, col), (row + 1, col)]:

                    # Check boundaries
                    if r < 0 or c < 0 or r >= m or c >= n:
                        continue

                    # Check visited and height condition
                    if visited[r][c] or heights[r][c] < heights[row][col]:
                        continue

                    # Mark as visited
                    visited[r][c] = True

                    # Add neighbour to queue
                    queue.append((r, c))

        # Pacific Ocean starting positions
        p_queue = deque()

        for j in range(n):
            if not pacific[0][j]:
                p_queue.append((0, j))
                pacific[0][j] = True

        for i in range(m):
            if not pacific[i][0]:
                p_queue.append((i, 0))
                pacific[i][0] = True

        # Run Pacific BFS
        bfs(p_queue, pacific)

        # Atlantic Ocean starting positions
        a_queue = deque()

        for j in range(n):
            if not atlantic[m-1][j]:
                a_queue.append((m - 1, j))
                atlantic[m - 1][j] = True

        for i in range(m):
            if not atlantic[i][n-1]:
                a_queue.append((i, n - 1))
                atlantic[i][n - 1] = True

        # Run Atlantic BFS
        bfs(a_queue, atlantic)

        # Find intersection of both oceans
        result = []

        for i in range(m):
            for j in range(n):

                if pacific[i][j] and atlantic[i][j]:
                    result.append([i, j])

        return result