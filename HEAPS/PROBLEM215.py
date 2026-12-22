# KTH LARGEST ELEMENT IN AN ARRAY


import heapq

class Solution:

    def findKthLargest(self, nums, k):

        # Create an empty Min Heap
        min_heap = []

        # Process every element in the array
        for num in nums:

            # Insert the current element into the Min Heap
            heapq.heappush(min_heap, num)

            # Maintain the heap size at most K
            if len(min_heap) > k:

                # Remove the smallest element
                heapq.heappop(min_heap)

        # The root contains the Kth largest element
        return min_heap[0]


# --------------------------------
# VS Code Input / Output
# --------------------------------

nums = [3, 2, 1, 5, 6, 4]
k = 2

solution = Solution()

answer = solution.findKthLargest(nums, k)

print("Kth Largest Element:", answer)
