#MINIMUM OPERATIONS TO MAKE THE ARRAY INCREASING 


class Solution:
    def minOperations(self, nums: list[int]) -> int:

        # Initialize the operation counter
        operations = 0

        # Start from index 1 because we compare with the previous element
        for i in range(1, len(nums)):

            # Check if the current element is less than or equal to the previous element
            if nums[i] <= nums[i - 1]:

                # Calculate how many increments are required
                increment = nums[i - 1] - nums[i] + 1

                # Add the required increments to the total operations
                operations += increment

                # Update the current element to make the array strictly increasing
                nums[i] = nums[i - 1] + 1

        # Return the minimum number of operations
        return operations


# Create an object of the Solution class
obj = Solution()

# Take array input from the user
nums = list(map(int, input("Enter array elements: ").split()))

# Call the method and display the result
result = obj.minOperations(nums)

print("Minimum operations:", result)
