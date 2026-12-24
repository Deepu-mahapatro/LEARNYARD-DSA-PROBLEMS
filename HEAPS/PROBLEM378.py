#KTH SMALLEST ELEMENT IN A SORTED MATRIX

import heapq


class Solution:
    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:

        min_heap = []
        count = 0
        result = 0

        # Step 1: Insert the first element of every row
        for i in range(len(matrix)):
            heapq.heappush(min_heap, (matrix[i][0], i, 0))

        # Step 2: Extract the smallest element K times
        while min_heap and count < k:

            # Get the smallest element
            value, row, col = heapq.heappop(min_heap)

            # Increase extraction count
            count += 1

            # Store the current extracted value
            result = value

            # Step 3: Move to the next column in the same row
            next_col = col + 1

            # Check whether another element exists in that row
            if next_col < len(matrix[row]):

                next_value = matrix[row][next_col]

                # Insert the next element into the Min Heap
                heapq.heappush(min_heap, (next_value, row, next_col))

        # Step 4: Return the Kth smallest element
        return result


# Driver code for VS Code
if __name__ == "__main__":

    matrix = [
        [1, 5, 9],
        [10, 11, 13],
        [12, 13, 15]
    ]

    k = 8

    obj = Solution()
    answer = obj.kthSmallest(matrix, k)

    print("Kth Smallest Element:", answer)