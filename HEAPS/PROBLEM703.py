
import heapq
from typing import List


class KthLargest:

    def __init__(self, k: int, nums: List[int]):

        # Store the required Kth largest position
        self.k = k

        # Min Heap to maintain the K largest elements
        self.min_heap = []

        # Insert initial elements into the Min Heap
        for num in nums:

            heapq.heappush(self.min_heap, num)

            # Maintain heap size at most K
            if len(self.min_heap) > self.k:
                heapq.heappop(self.min_heap)

    def add(self, val: int) -> int:

        # Insert the new value
        heapq.heappush(self.min_heap, val)

        # Remove the smallest element if size exceeds K
        if len(self.min_heap) > self.k:
            heapq.heappop(self.min_heap)

        # Return the Kth largest element
        return self.min_heap[0]


# Driver Code
def main():

    # Take K as input
    k = int(input("Enter K: "))

    # Take initial array as input
    nums = list(map(int, input("Enter initial elements: ").split()))

    # Create KthLargest object
    kth_largest = KthLargest(k, nums)

    # Take number of incoming elements
    q = int(input("Enter number of new elements: "))

    # Process each new element
    for _ in range(q):

        val = int(input("Enter new element: "))

        result = kth_largest.add(val)

        print("Kth Largest Element:", result)


if __name__ == "__main__":
    main()
