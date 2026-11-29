#MINIMUM MAXIMUM PAIR SUM IN ARRAY


def minPairSum(nums):

    # Sort the array in ascending order
    nums.sort()

    # Initialize two pointers
    left = 0
    right = len(nums) - 1
    result = 0

    while left < right:

        # Pair smallest and largest elements
        pair_sum = nums[left] + nums[right]

        # Update the maximum pair sum
        result = max(result, pair_sum)

        # Move pointers towards the center
        left += 1
        right -= 1

    return result


# Get input from the user
nums = list(map(int, input("Enter array elements: ").split()))

# Print the result
print("Minimum maximum pair sum:", minPairSum(nums))
