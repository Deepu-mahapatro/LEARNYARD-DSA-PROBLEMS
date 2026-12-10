#MIN COST CLIMBING STAIRS

class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:

        n = len(cost)

        # Create a 1D DP array
        # -1 means the state has not been calculated
        dp = [-1] * n

        def solve(i):

            # Base case: reached or crossed the top
            if i >= n:
                return 0

            # If already calculated, return stored result
            if dp[i] != -1:
                return dp[i]

            # Option 1: Climb one step
            one_step = solve(i + 1)

            # Option 2: Climb two steps
            two_steps = solve(i + 2)

            # Calculate minimum cost from current stair
            dp[i] = cost[i] + min(one_step, two_steps)

            return dp[i]

        # We can start from stair 0 or stair 1
        return min(solve(0), solve(1))


# VS Code execution
if __name__ == "__main__":

    cost = list(map(int, input("Enter stair costs: ").split()))

    solution = Solution()

    result = solution.minCostClimbingStairs(cost)

    print("Minimum climbing cost:", result)
