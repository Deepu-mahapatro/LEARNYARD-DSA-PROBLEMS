#MIN COST CLIMBING STAIRS


class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:

        n = len(cost)

        # Base cases
        prev2 = cost[0]  # dp[i-2]
        prev1 = cost[1]  # dp[i-1]

        # Calculate DP values from index 2
        for i in range(2, n):

            # Current minimum cost
            curr = cost[i] + min(prev1, prev2)

            # Move previous values forward
            prev2 = prev1
            prev1 = curr

        # We can reach the top from either last or second-last stair
        return min(prev1, prev2)


# VS Code execution
if __name__ == "__main__":

    cost = list(map(int, input("Enter stair costs: ").split()))

    solution = Solution()

    result = solution.minCostClimbingStairs(cost)

    print("Minimum climbing cost:", result)
