#MAXIMUM BAGS WITH FULL CAPACITY OF ROCKS

from typing import List


class Solution:
    def maximumBags(
        self,
        capacity: List[int],
        rocks: List[int],
        additionalRocks: int
    ) -> int:

        n = len(capacity)

        # Calculate the remaining capacity of each bag
        remaining = [
            capacity[i] - rocks[i] for i in range(n)
        ]

        # Sort in ascending order to fill easier bags first
        remaining.sort()

        count = 0

        for required in remaining:

            # Stop if we cannot completely fill the bag
            if required > additionalRocks:
                break

            # Fill the current bag
            additionalRocks -= required

            # Increment the number of completely filled bags
            count += 1

        return count


# Driver code for VS Code
if __name__ == "__main__":

    capacity = [2, 3, 4, 5]
    rocks = [1, 2, 4, 4]
    additionalRocks = 2

    obj = Solution()

    print(obj.maximumBags(
        capacity, rocks, additionalRocks
    ))