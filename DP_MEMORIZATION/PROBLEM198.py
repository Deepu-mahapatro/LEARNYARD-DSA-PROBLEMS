#HOUSE ROBBER


# House Robber - Memoization (Top-Down DP)

def rob(nums):

    n = len(nums)

    # Step 1: Create a DP array to store calculated results
    dp = [-1] * n

    # Step 2: Define the recursive function
    def solve(i):

        # Step 3: Base conditions
        # If index becomes negative, no money can be robbed
        if i < 0:
            return 0

        # Step 4: Check if the result is already calculated
        if dp[i] != -1:
            return dp[i]

        # Step 5: Two possible choices

        # Choice 1: Rob the current house
        # We cannot rob the previous house
        rob_current = nums[i] + solve(i - 2)

        # Choice 2: Skip the current house
        # We can consider the previous house
        skip_current = solve(i - 1)

        # Step 6: Store the maximum of both choices
        dp[i] = max(rob_current, skip_current)

        return dp[i]

    # Step 7: Start from the last house
    return solve(n - 1)


# Main function - VS Code execution
if __name__ == "__main__":

    nums = list(map(int, input("Enter house values: ").split()))

    result = rob(nums)

    print("Maximum amount:", result)
