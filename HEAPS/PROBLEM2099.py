#FIND SUBSEQUENCE OF LENGTH K WITH THE LARGEST SUM


import heapq
from typing import List

class Solution:
    def maxSubsequence(self, nums: List[int], k: int) -> List[int]:

        min_heap = []
        result = []

        # Maintain the k largest elements
        index = 0

        for num in nums:
            heapq.heappush(min_heap, (num, index))

            if len(min_heap) > k:
                heapq.heappop(min_heap)

            index += 1

        # Extract selected elements
        while min_heap:
            num, index = heapq.heappop(min_heap)
            result.append((index, num))

        # Restore original order
        result.sort()

        # Keep only the actual numbers
        for i in range(len(result)):
            result[i] = result[i][1]

        return result


# Driver Code
if __name__ == "__main__":
    nums = list(map(int, input("Enter array elements: ").split()))
    k = int(input("Enter k: "))

    sol = Solution()
    result = sol.maxSubsequence(nums, k)

    print("Final Result:", result)
