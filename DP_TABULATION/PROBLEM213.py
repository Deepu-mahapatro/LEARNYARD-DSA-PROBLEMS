#HOUSE ROBBER II (OPTIMAL SOLUTION )


class Solution:
    def rob(self, nums: list[int]) -> int:

        n = len(nums)

        if n == 1:
            return nums[0]

        # Create 2D DP array
        dp = [[0] * 2 for _ in range(n + 2)]

        # Traverse backwards
        for i in range(n - 1, -1, -1):

            for robbed_first in (0, 1):

                # Cannot rob last house if first house was robbed
                if i == n - 1 and robbed_first == 1:
                    dp[i][robbed_first] = 0
                    continue

                # Update state if we rob the first house
                rob_col = 1 if i == 0 else robbed_first

                # Skip current house
                skip = dp[i + 1][robbed_first]

                # Rob current house
                take = nums[i] + dp[i + 2][rob_col]

                # Store maximum
                dp[i][robbed_first] = max(skip, take)

        return dp[0][0]
