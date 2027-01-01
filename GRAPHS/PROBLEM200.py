#NUMBER OF ISLANDS 


#DSF APPROACH

grid = [
    ["1","1","0","0","0"],
    ["1","1","0","0","0"],
    ["0","0","1","0","0"],
    ["0","0","0","1","1"]
]

m = len(grid)
n = len(grid[0])

count = 0
visited = [[False] * n for _ in range(m)]


def dfs(row, col):

    if row < 0 or col < 0 or row >= m or col >= n:
        return

    if grid[row][col] == "0" or visited[row][col]:
        return

    visited[row][col] = True

    dfs(row, col - 1)  # Left
    dfs(row, col + 1)  # Right
    dfs(row - 1, col)  # Top
    dfs(row + 1, col)  # Bottom


for i in range(m):
    for j in range(n):

        if grid[i][j] == "1" and not visited[i][j]:

            count += 1
            dfs(i, j)


print("Number of Islands:", count)



#BFS APPROACH
from collections import deque

grid = [
    ["1","1","0","0","0"],
    ["1","1","0","0","0"],
    ["0","0","1","0","0"],
    ["0","0","0","1","1"]
]

m = len(grid)
n = len(grid[0])

count = 0
visited = [[False] * n for _ in range(m)]


def bfs(row, col):

    queue = deque([(row, col)])
    visited[row][col] = True

    while queue:

        row, col = queue.popleft()

        for r, c in [(row, col-1), (row, col+1),
                     (row-1, col), (row+1, col)]:

            if r < 0 or c < 0 or r >= m or c >= n:
                continue

            if grid[r][c] == "0" or visited[r][c]:
                continue

            visited[r][c] = True
            queue.append((r, c))


for i in range(m):
    for j in range(n):

        if grid[i][j] == "1" and not visited[i][j]:

            count += 1
            bfs(i, j)


print("Number of Islands:", count)