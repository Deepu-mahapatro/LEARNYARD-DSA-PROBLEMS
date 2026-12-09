#HOUSE ROBBER 


# House Robber - Tabulation with Space Optimization

def rob(nums):

    n = len(nums)

    # Step 1: Handle base conditions
    if n == 1:
        return nums[0]

    # Step 2: Initialize previous two states
    prev1 = nums[0]
    prev2 = max(nums[0], nums[1])

    # Step 3: Start from the third house
    for i in range(2, n):

        # Choice 1: Rob the current house
        rob_current = nums[i] + prev1

        # Choice 2: Skip the current house
        skip_current = prev2

        # Calculate the maximum amount
        curr = max(rob_current, skip_current)

        # Step 4: Update previous states
        prev1 = prev2
        prev2 = curr

    # Step 5: Return the final maximum amount
    return prev2


# Main function - VS Code execution
if __name__ == "__main__":

    nums = list(map(int, input("Enter house values: ").split()))

    result = rob(nums)

    print("Maximum amount:", result)



# House Robber - Tabulation (Bottom-Up DP)

# def rob(nums):

#     n = len(nums)

#     # Step 1: Handle base conditions
#     if n == 1:
#         return nums[0]

#     # Step 2: Create a DP array
#     dp = [0] * n

#     # Step 3: Initialize base conditions
#     dp[0] = nums[0]
#     dp[1] = max(nums[0], nums[1])

#     # Step 4: Calculate maximum money for each house
#     for i in range(2, n):

#         # Choice 1: Rob the current house
#         rob_current = nums[i] + dp[i - 2]

#         # Choice 2: Skip the current house
#         skip_current = dp[i - 1]

#         # Store the maximum result
#         dp[i] = max(rob_current, skip_current)

#     # Step 5: Return the maximum money
#     return dp[n - 1]


# # Main function - VS Code execution
# if __name__ == "__main__":

#     nums = list(map(int, input("Enter house values: ").split()))

#     result = rob(nums)

#     print("Maximum amount:", result)
