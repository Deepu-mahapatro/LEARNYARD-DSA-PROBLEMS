#TAKE GIFTS FROM THE RICHEST PILE 


import heapq
import math
from typing import List

class Solution:
    def pickGifts(self, gifts: List[int], k: int) -> int:
        max_heap = []
        result = 0

        # Build Max Heap
        for gift in gifts:
            heapq.heappush(max_heap, -gift)

        # Perform exactly k operations
        for _ in range(k):
            largest = -heapq.heappop(max_heap)
            updated = math.isqrt(largest)
            heapq.heappush(max_heap, -updated)

        # Calculate remaining gifts
        for gift in max_heap:
            result += -gift

        return result


# Driver Code
if __name__ == "__main__":
    gifts = list(map(int, input("Enter gifts: ").split()))
    k = int(input("Enter k: "))

    sol = Solution()
    result = sol.pickGifts(gifts, k)

    print("Remaining gifts:", result)
