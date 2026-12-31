#THE K WEAKEST ROWS IN A MATRIX


import heapq
from typing import List


class Solution:
    def kWeakestRows(self, mat: List[List[int]], k: int) -> List[int]:

        # Step 1: Initialize variables
        max_heap = []
        result = []

        # Step 2: Process each row
        for index in range(len(mat)):

            # Count the soldiers in the current row
            soldiers = sum(mat[index])

            # Step 3: Push into Max Heap
            # Negative values simulate a Max Heap
            heapq.heappush(max_heap, (-soldiers, -index))

            # Step 4: Maintain heap size K
            if len(max_heap) > k:
                heapq.heappop(max_heap)

        # Step 5: Extract selected row indices
        while max_heap:

            soldiers, index = heapq.heappop(max_heap)

            # Convert negative index back to positive
            result.append(-index)

        # Step 6: Reverse to get weakest to strongest
        result.reverse()

        return result


# Driver Code for VS Code
if __name__ == "__main__":

    m = int(input("Enter number of rows: "))
    n = int(input("Enter number of columns: "))

    mat = []

    for i in range(m):
        row = list(map(int, input("Enter row elements: ").split()))
        mat.append(row)

    k = int(input("Enter k: "))

    sol = Solution()

    result = sol.kWeakestRows(mat, k)

    print("K Weakest Rows:", result)
