#FROG JUMP 


from functools import cache


class Solution:
    def canCross(self, stones: list[int]) -> bool:

        n = len(stones)

        # The first jump must be exactly 1
        if n > 1 and stones[1] != 1:
            return False

        # Store each stone's position and its index
        # Example: {0: 0, 1: 1, 3: 2, 5: 3}
        position_to_index = {
            position: i
            for i, position in enumerate(stones)
        }

        # Memoization using @cache
        # i = current stone index
        # k = previous jump length
        @cache
        def dp(i, k):

            # Base case: frog reached the last stone
            if i == n - 1:
                return True

            # Try three possible jump lengths
            # Previous jump - 1, previous jump, previous jump + 1
            for jump in (k - 1, k, k + 1):

                # Jump length must be positive
                if jump <= 0:
                    continue

                # Calculate the next stone's position
                next_position = stones[i] + jump

                # Check whether a stone exists at that position
                if next_position in position_to_index:

                    # Get the index of the next stone
                    next_index = position_to_index[next_position]

                    # Recursively check whether we can reach the end
                    # Current jump becomes the previous jump
                    if dp(next_index, jump):
                        return True

            # No valid path found
            return False

        # Start from the first stone with previous jump = 0
        return dp(0, 0)


# Run the solution in VS Code
if __name__ == "__main__":

    # Example input: 0 1 3 5 6 8 12 17
    stones = list(map(int, input("Enter stone positions: ").split()))

    solution = Solution()

    result = solution.canCross(stones)

    print("Can the frog cross?", result)
