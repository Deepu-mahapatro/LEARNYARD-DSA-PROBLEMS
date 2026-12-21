#LAST STONE WEIGHT 


import heapq


def last_stone_weight(stones):

    # Step 1: Convert stone weights into negative values
    # This simulates a Max Heap using Python's Min Heap
    max_heap = [-stone for stone in stones]

    # Step 2: Initialize the Max Heap
    heapq.heapify(max_heap)

    # Step 3: Continue until at most one stone remains
    while len(max_heap) > 1:

        # Extract the heaviest stone (y)
        first_stone = -heapq.heappop(max_heap)

        # Extract the second heaviest stone (x)
        second_stone = -heapq.heappop(max_heap)

        # Step 4: Calculate the difference (y - x)
        difference = first_stone - second_stone

        # Step 5: If the stones have different weights
        if difference > 0:

            # Insert the remaining stone back into the Max Heap
            heapq.heappush(max_heap, -difference)

        # If both stones have equal weights
        elif difference == 0:

            # Both stones are destroyed
            # Move to the next iteration
            continue

    # Step 6: Return the remaining stone's weight
    if max_heap:
        return -max_heap[0]

    # If no stones remain, return 0
    return 0


# --------------------------------
# VS Code: Main Program
# --------------------------------

# Read stone weights from the user
stones = list(map(int, input("Enter stone weights: ").split()))

# Call the function
result = last_stone_weight(stones)

# Print the final result
print("Last Stone Weight:", result)
