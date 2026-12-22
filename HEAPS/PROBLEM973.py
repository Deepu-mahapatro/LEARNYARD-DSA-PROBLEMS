# K CLOSEST POINTS TO ORIGIN 


import heapq

class Solution:

    def kClosest(self, points, k):

        # Max Heap to maintain the K closest points
        max_heap = []

        # Process every point
        for x, y in points:

            # Calculate squared distance and insert into Max Heap
            heapq.heappush(max_heap, (-(x*x + y*y), x, y))

            # Maintain heap size at most K
            if len(max_heap) > k:

                # Remove the farthest point
                heapq.heappop(max_heap)

        # Store the K closest points
        result = []

        # Extract the remaining points from the heap
        while max_heap:

            distance, x, y = heapq.heappop(max_heap)

            # Store only the original coordinates
            result.append([x, y])

        # Return the K closest points
        return result


# -------------------------------
# VS Code Input / Output
# -------------------------------

points = [[3, 3], [5, -1], [-2, 4]]
k = 2

solution = Solution()

answer = solution.kClosest(points, k)

print("K Closest Points:", answer)
