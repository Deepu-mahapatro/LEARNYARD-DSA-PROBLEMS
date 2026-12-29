#DIVIDE INTERVALS INTO MINIMUM NUMBER OF GROUPS 


import heapq
from typing import List


class Solution:
    def minGroups(self, intervals: List[List[int]]) -> int:

        # Step 1: Initialize Min Heap
        min_heap = []

        # Step 2: Sort intervals by starting point
        intervals.sort()

        # Step 3: Process each interval
        for interval in intervals:

            start = interval[0]
            end = interval[1]

            # Step 4: Check if an existing group can be reused
            if min_heap and min_heap[0] < start:
                heapq.heappop(min_heap)

            # Step 5: Add the current ending point
            heapq.heappush(min_heap, end)

        # Step 6: Return the minimum number of groups
        return len(min_heap)


# Driver Code for VS Code
if __name__ == "__main__":

    n = int(input("Enter number of intervals: "))

    intervals = []

    for i in range(n):
        start, end = map(
            int, input("Enter interval start and end: ").split()
        )
        intervals.append([start, end])

    sol = Solution()

    result = sol.minGroups(intervals)

    print("Minimum number of groups:", result)
