#SLIDING WINDOW MEDIAN


import heapq

class Solution:
    def medianSlidingWindow(self, nums, k):

        max_heap = []
        min_heap = []
        delayed = {}

        result = []

        small_size = 0
        large_size = 0

        # Remove invalid elements from heap top
        def prune(heap):

            while heap:

                if heap is max_heap:
                    num = -heap[0]
                else:
                    num = heap[0]

                if num in delayed:
                    heapq.heappop(heap)

                    delayed[num] -= 1

                    if delayed[num] == 0:
                        del delayed[num]
                else:
                    break

        # Balance both heaps
        def balance():

            nonlocal small_size, large_size

            if small_size > large_size + 1:

                num = -heapq.heappop(max_heap)
                heapq.heappush(min_heap, num)

                small_size -= 1
                large_size += 1

                prune(max_heap)

            elif small_size < large_size:

                num = heapq.heappop(min_heap)
                heapq.heappush(max_heap, -num)

                large_size -= 1
                small_size += 1

                prune(min_heap)

        # Add a number
        def add_num(num):

            nonlocal small_size, large_size

            if not max_heap or num <= -max_heap[0]:
                heapq.heappush(max_heap, -num)
                small_size += 1
            else:
                heapq.heappush(min_heap, num)
                large_size += 1

            balance()

        # Remove outgoing number
        def remove_num(num):

            nonlocal small_size, large_size

            delayed[num] = delayed.get(num, 0) + 1

            if num <= -max_heap[0]:

                small_size -= 1

                if num == -max_heap[0]:
                    prune(max_heap)

            else:

                large_size -= 1

                if min_heap and num == min_heap[0]:
                    prune(min_heap)

            balance()

        # Calculate median
        def get_median():

            prune(max_heap)
            prune(min_heap)

            if k % 2 == 1:
                return float(-max_heap[0])

            return (-max_heap[0] + min_heap[0]) / 2

        # Build first window
        for i in range(k):
            add_num(nums[i])

        result.append(get_median())

        # Slide the window
        for i in range(k, len(nums)):

            outgoing = nums[i - k]
            incoming = nums[i]

            remove_num(outgoing)
            add_num(incoming)

            result.append(get_median())

        return result


# Input
nums = list(map(int, input("Enter array elements: ").split()))
k = int(input("Enter window size: "))

sol = Solution()
result = sol.medianSlidingWindow(nums, k)

print("Sliding Window Medians:", result)
