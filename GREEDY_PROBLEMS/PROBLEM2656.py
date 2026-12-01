#MAXIMUM SUM WITH EXACTLY K ELEMENTS 


class Solution:
    def maximizeSum(self, nums: list[int], k: int) -> int:

        # Find the largest element in the array
        maximum = max(nums)

        # Initialize the total sum
        total = 0

        # Repeat the operation exactly k times
        for _ in range(k):

            # Add the current maximum to the total
            total += maximum

            # Increment the maximum by 1
            maximum += 1

        # Return the final sum
        return total


# Create an object of the Solution class
obj = Solution()

# Take array input from the user
nums = list(map(int, input("Enter array elements: ").split()))

# Take k input from the user
k = int(input("Enter k: "))

# Call the method and display the result
result = obj.maximizeSum(nums, k)

print("Maximum sum:", result)
