#HOUSE ROBBER II


# House Robber II - Memoization (Top-Down DP)

def rob(nums):

    n = len(nums)

    # Base condition
    if n == 1:
        return nums[0]

    # Case 1: Exclude the last house
    arr1 = nums[:-1]
    dp1 = [-1] * len(arr1)

    def solve1(i):

        # Base condition
        if i < 0:
            return 0

        # Check previously calculated result
        if dp1[i] != -1:
            return dp1[i]

        # Choice 1: Rob current house
        rob_current = arr1[i] + solve1(i - 2)

        # Choice 2: Skip current house
        skip_current = solve1(i - 1)

        # Store maximum result
        dp1[i] = max(rob_current, skip_current)

        return dp1[i]

    case1 = solve1(len(arr1) - 1)

    # Case 2: Exclude the first house
    arr2 = nums[1:]
    dp2 = [-1] * len(arr2)

    def solve2(i):

        # Base condition
        if i < 0:
            return 0

        # Check previously calculated result
        if dp2[i] != -1:
            return dp2[i]

        # Choice 1: Rob current house
        rob_current = arr2[i] + solve2(i - 2)

        # Choice 2: Skip current house
        skip_current = solve2(i - 1)

        # Store maximum result
        dp2[i] = max(rob_current, skip_current)

        return dp2[i]

    case2 = solve2(len(arr2) - 1)

    # Return maximum of both cases
    return max(case1, case2)


# VS Code execution
if __name__ == "__main__":

    nums = list(map(int, input("Enter house values: ").split()))

    print("Maximum amount:", rob(nums))
