#FIND MEDIAN FROM DATA STREAM 


import heapq


class MedianFinder:

    def __init__(self):

        # Max Heap: Stores the smaller half
        self.small = []

        # Min Heap: Stores the larger half
        self.large = []


    def addNum(self, num: int) -> None:

        # Step 1: Insert into the correct heap
        if not self.small or num <= -self.small[0]:
            heapq.heappush(self.small, -num)

        else:
            heapq.heappush(self.large, num)


        # Step 2: Balance both heaps
        if len(self.small) > len(self.large) + 1:

            heapq.heappush(
                self.large,
                -heapq.heappop(self.small)
            )

        elif len(self.small) < len(self.large):

            heapq.heappush(
                self.small,
                -heapq.heappop(self.large)
            )


    def findMedian(self) -> float:

        # Case 1: Both heaps have equal sizes
        if len(self.small) == len(self.large):

            return (-self.small[0] + self.large[0]) / 2

        # Case 2: Max Heap has one extra element
        return -self.small[0]


# ---------------------------------
# Main: Test the MedianFinder class
# ---------------------------------

medianFinder = MedianFinder()

# Test Case 1
medianFinder.addNum(1)
medianFinder.addNum(2)

print(medianFinder.findMedian())
# Output: 1.5


# Test Case 2
medianFinder.addNum(3)

print(medianFinder.findMedian())
# Output: 2.0


# Test Case 3
medianFinder.addNum(4)
medianFinder.addNum(5)

print(medianFinder.findMedian())
# Output: 3.0


# Test Case 4
medianFinder.addNum(6)

print(medianFinder.findMedian())
# Output: 3.5


# Test Case 5: Negative numbers
medianFinder2 = MedianFinder()

medianFinder2.addNum(-5)
medianFinder2.addNum(-2)
medianFinder2.addNum(-10)

print(medianFinder2.findMedian())
# Output: -5.0
