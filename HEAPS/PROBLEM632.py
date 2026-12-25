#SMALLEST RANGE COVERING ELEMENTS FROM K LISTS

import heapq
class Solution:
    def smallestRange(self, nums):

        # Step 1: Initialize the required variables
        min_heap = []

        current_max = float('-inf')

        smallest_range = float('inf')

        range_start = 0
        range_end = 0

        # Step 2: Insert the first element from every list
        for i in range(len(nums)):

            value = nums[i][0]

            # Store (value, list_index, element_index)
            heapq.heappush(min_heap, (value, i, 0))

            # Maintain the maximum among current elements
            current_max = max(current_max, value)

        # Step 3: Process elements until one list is exhausted
        while True:

            # Extract the minimum element
            minimum, list_index, element_index = heapq.heappop(min_heap)

            # Step 4: Calculate the current range
            current_range = current_max - minimum

            # Step 5: Update the smallest range
            if current_range < smallest_range:
                smallest_range = current_range
                range_start = minimum
                range_end = current_max

            # Step 6: Find the next element in the same list
            next_index = element_index + 1

            # Stop if that list has no more elements
            if next_index == len(nums[list_index]):
                break

            # Get the next element
            next_value = nums[list_index][next_index]

            # Step 7: Insert the next element into the heap
            heapq.heappush(
                min_heap,
                (next_value, list_index, next_index)
            )

            # Update the current maximum
            current_max = max(current_max, next_value)

        # Step 8: Return the smallest range
        return [range_start, range_end]


# Driver code
if __name__ == "__main__":

    nums = [
        [4, 10, 15, 24, 26],
        [0, 9, 12, 20],
        [5, 18, 22, 30]
    ]

    solution = Solution()

    result = solution.smallestRange(nums)

    print("Smallest Range:", result)
