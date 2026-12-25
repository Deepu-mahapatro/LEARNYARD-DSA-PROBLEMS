#HEAP SORT

#FROM BIG TO SMALL
def heapify(nums, n, i):

    # Assume the current parent is the largest
    largest = i

    # Calculate left and right child indices
    left = 2 * i + 1
    right = 2 * i + 2

    # Check if left child is greater than parent
    if left < n and nums[left] > nums[largest]:
        largest = left

    # Check if right child is greater than current largest
    if right < n and nums[right] > nums[largest]:
        largest = right

    # If a child is larger, swap with the parent
    if largest != i:

        nums[i], nums[largest] = nums[largest], nums[i]

        # Continue heapifying the affected subtree
        heapify(nums, n, largest)


def heap_sort(nums):

    n = len(nums)

    # Phase 1: Build Max Heap
    for i in range((n // 2) - 1, -1, -1):
        heapify(nums, n, i)

    # Phase 2: Extract maximum and sort
    for i in range(n - 1, 0, -1):

        # Move the largest element to the end
        nums[0], nums[i] = nums[i], nums[0]

        # Restore Max Heap in the remaining elements
        heapify(nums, i, 0)

    return nums


# Driver code
if __name__ == "__main__":

    nums = [4, 10, 3, 5, 1]

    print("Original Array:", nums)

    result = heap_sort(nums)

    print("Sorted Array:", result)
    
    
#FROM SMALL TO BIG 
def heapify(nums, n, i):

    smallest = i

    left = 2 * i + 1
    right = 2 * i + 2

    # Check left child
    if left < n and nums[left] < nums[smallest]:
        smallest = left

    # Check right child
    if right < n and nums[right] < nums[smallest]:
        smallest = right

    # Swap if a smaller child exists
    if smallest != i:

        nums[i], nums[smallest] = nums[smallest], nums[i]

        heapify(nums, n, smallest)


def heap_sort(nums):

    n = len(nums)

    # Phase 1: Build Min Heap
    for i in range((n // 2) - 1, -1, -1):
        heapify(nums, n, i)

    # Phase 2: Move minimum to the end
    for i in range(n - 1, 0, -1):

        nums[0], nums[i] = nums[i], nums[0]

        heapify(nums, i, 0)

    return nums


nums = [4, 10, 3, 5, 1]

print(heap_sort(nums))