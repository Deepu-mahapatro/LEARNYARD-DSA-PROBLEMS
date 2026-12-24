#MERGE K SORTED ARRAYS

import heapq


def mergeKArrays(arr):

    # Step 1: Initialize Min Heap and result
    min_heap = []
    result = []

    # Step 2: Insert the first element of every array
    for i in range(len(arr)):

        # Check whether the current array is non-empty
        if arr[i]:

            # Store (value, array_index, element_index)
            heapq.heappush(
                min_heap,
                (arr[i][0], i, 0)
            )

    # Step 3: Process elements until the Min Heap is empty
    while min_heap:

        # Extract the smallest element
        value, array_index, element_index = heapq.heappop(min_heap)

        # Add the extracted value to the result
        result.append(value)

        # Step 4: Move to the next element in the same array
        next_index = element_index + 1

        # Check whether the next element exists
        if next_index < len(arr[array_index]):

            # Get the next element
            next_value = arr[array_index][next_index]

            # Insert the next element into the Min Heap
            heapq.heappush(
                min_heap,
                (next_value, array_index, next_index)
            )

    # Step 5: Return the final sorted array
    return result


# Main function
if __name__ == "__main__":

    arr = [
        [2, 6, 12],
        [1, 9],
        [23, 34, 90]
    ]

    result = mergeKArrays(arr)

    print("Merged Sorted Array:", result)