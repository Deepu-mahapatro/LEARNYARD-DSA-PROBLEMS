#CLIMBING STAIRS


# Climbing Stairs - Memoization (Top-Down DP)

def climbStairs(n):

    # Step 1: Create a DP array to store previously calculated results
    dp = [-1] * (n + 1)

    # Step 2: Define the recursive function
    def solve(n):

        # Step 3: Base conditions
        if n == 1:
            return 1

        if n == 2:
            return 2

        # Step 4: If the result is already calculated, return it
        if dp[n] != -1:
            return dp[n]

        # Step 5: Calculate the result using previous two states
        dp[n] = solve(n - 1) + solve(n - 2)

        return dp[n]

    # Step 6: Return the answer for n stairs
    return solve(n)


# Main function - VS Code execution
if __name__ == "__main__":

    n = int(input("Enter number of stairs: "))

    result = climbStairs(n)

    print("Number of ways:", result)
