#MINIMUM COST TO EQUALIZE AN ARRAY 

def minCostToEqualizeArray(nums, cost1, cost2):

    MOD = 10**9 + 7

    # Find basic properties of the array
    n = len(nums)
    mx = max(nums)
    mn = min(nums)
    total = sum(nums)

    # Total increments required to reach the maximum
    diff = n * mx - total

    # If single operations are cheaper or equally efficient,
    # or there are at most two elements
    if n <= 2 or cost2 >= 2 * cost1:
        return (diff * cost1) % MOD

    # Calculate the minimum cost for a particular target
    def calculate(target):

        # Total increments required
        total_diff = n * target - total

        # Largest individual increment requirement
        max_diff = target - mn

        # Maximum possible double operations
        pairs = min(total_diff // 2, total_diff - max_diff)

        # Remaining single operations
        singles = total_diff - 2 * pairs

        return pairs * cost2 + singles * cost1

    # Find the target where increment requirements become balanced
    # Ceiling division avoids floating-point calculations
    balance = (total - 2 * mn + n - 3) // (n - 2)

    # Target cannot be smaller than the maximum element
    target = max(mx, balance)

    # Check only important candidate targets
    candidates = [mx, mx + 1, target - 1, target, target + 1]

    # Find the minimum cost among valid candidates
    result = min(
        calculate(t) for t in candidates if t >= mx
    )

    return result % MOD


# Driver code
nums = [2, 3, 3, 3, 5]
cost1 = 2
cost2 = 1

result = minCostToEqualizeArray(nums, cost1, cost2)

print("Minimum Cost:", result)