#TOP K FREQUENT ELEMENTS 


import heapq


def topKFrequent(nums, k):

    # Step 1: Initialize the frequency hash map
    freq = {}

    # Step 2: Count the frequency of each element
    for num in nums:
        freq[num] = freq.get(num, 0) + 1

    # Step 3: Initialize an empty Min Heap
    min_heap = []

    # Step 4: Insert elements into the Min Heap
    for num, frequency in freq.items():

        # Store (frequency, element) in the Min Heap
        heapq.heappush(min_heap, (frequency, num))

        # Maintain the heap size at k
        if len(min_heap) > k:

            # Remove the element with the smallest frequency
            heapq.heappop(min_heap)

    # Step 5: Extract the top k frequent elements
    result = []

    while min_heap:

        # Extract frequency and element
        frequency, num = heapq.heappop(min_heap)

        # Store only the element in the result
        result.append(num)

    # Step 6: Return the final answer
    return result


# Main function
if __name__ == "__main__":

    nums = [1, 1, 1, 2, 2, 3]
    k = 2

    answer = topKFrequent(nums, k)

    print("Top K Frequent Elements:", answer)
