#FROG JUMP 

class Solution:
    def canCross(self, stones: list[int]) -> bool:

        n = len(stones)

        if n == 1:
            return True

        if stones[1] != 1:
            return False

        # Map stone position to its index
        position_to_index = {
            position: i
            for i, position in enumerate(stones)
        }

        # Each set stores the jump lengths
        # with which the frog can reach that stone
        dp = [set() for _ in range(n)]

        # Starting state
        dp[0].add(0)

        # Traverse each stone
        for i in range(n):

            # Try every reachable previous jump length
            for k in dp[i]:

                # Try k-1, k and k+1
                for jump in (k - 1, k, k + 1):

                    if jump <= 0:
                        continue

                    next_position = stones[i] + jump

                    # Check whether the next stone exists
                    if next_position in position_to_index:

                        next_index = position_to_index[next_position]

                        # Store the new reachable jump length
                        dp[next_index].add(jump)

                        # Destination reached
                        if next_index == n - 1:
                            return True

        return False


if __name__ == "__main__":

    stones = list(map(int, input("Enter stone positions: ").split()))

    solution = Solution()

    print("Can the frog cross?", solution.canCross(stones))
