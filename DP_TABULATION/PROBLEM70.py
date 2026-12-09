#CLIMBING STAIRS


# Climbing Stairs - Tabulation with Space Optimization

def climbStairs(n):

    # Step 1: Handle base conditions
    if n == 1:
        return 1

    if n == 2:
        return 2

    # Step 2: Initialize previous two states
    prev1 = 1  # Ways to reach step 1
    prev2 = 2  # Ways to reach step 2

    # Step 3: Start calculating from step 3
    for i in range(3, n + 1):

        # Calculate current number of ways
        curr = prev1 + prev2

        # Update previous states
        prev1 = prev2
        prev2 = curr

    # Step 4: Return the final answer
    return prev2


# Main function - VS Code execution
if __name__ == "__main__":

    n = int(input("Enter number of stairs: "))

    result = climbStairs(n)

    print("Number of ways:", result)



#
# Climbing Stairs - Tabulation (Bottom-Up DP)

# def climbStairs(n):

#     # Step 1: Create a DP array
#     dp = [0] * (n + 1)

#     # Step 2: Initialize base conditions
#     dp[1] = 1

#     if n >= 2:
#         dp[2] = 2

#     # Step 3: Calculate the number of ways for each stair
#     for i in range(3, n + 1):

#         # Current state depends on the previous two states
#         dp[i] = dp[i - 1] + dp[i - 2]

#     # Step 4: Return the final answer
#     return dp[n]


# # Main function - VS Code execution
# if __name__ == "__main__":

#     n = int(input("Enter number of stairs: "))

#     result = climbStairs(n)

#     print("Number of ways:", result)
