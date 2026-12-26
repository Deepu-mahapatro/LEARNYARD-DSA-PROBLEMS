#FURTHEST BUILDING YOU CNA REACH

import heapq

class Solution:
    def furthestBuilding(self, heights, bricks, ladders):

        min_heap = []

        for i in range(len(heights) - 1):

            # Calculate the height difference
            diff = heights[i + 1] - heights[i]

            # Only positive climbs require resources
            if diff > 0:
                heapq.heappush(min_heap, diff)

            # If climbs exceed available ladders
            if len(min_heap) > ladders:

                # Pay for the smallest climb using bricks
                bricks -= heapq.heappop(min_heap)

                # If bricks become negative, stop
                if bricks < 0:
                    return i

        # All buildings were reachable
        return len(heights) - 1


# Test
heights = [1, 5, 2, 7, 10]
bricks = 5
ladders = 1

solution = Solution()
print(solution.furthestBuilding(heights, bricks, ladders))

# Output: 3