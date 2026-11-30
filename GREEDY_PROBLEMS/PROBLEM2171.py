#REMOVING MINIMUM NUMBER OF MAGIC BEANS 


def minimumRemoval(beans):
    # Step 1: Sort the array in ascending order
    # This helps us identify which bags should be emptied
    # and which bags should retain beans.
    beans.sort()

    # Step 2: Calculate the total number of beans
    total = sum(beans)

    # Step 3: Get the total number of bags
    n = len(beans)

    # Step 4: Initially assume we remove all beans
    # We will update this whenever we find a smaller removal.
    min_removal = total

    # Step 5: Iterate through every bag
    # Each beans[i] represents a possible target value.
    for i in range(n):

        # Calculate how many bags can remain non-empty.
        # All bags before index i will be completely emptied.
        remaining_bags = n - i

        # Calculate the number of beans we can retain.
        # Every remaining bag will contain beans[i] beans.
        kept_beans = beans[i] * remaining_bags

        # Calculate the number of beans that must be removed.
        removal = total - kept_beans

        # Update the minimum number of removals.
        min_removal = min(min_removal, removal)

    # Step 6: Return the minimum number of beans removed.
    return min_removal


# --------------------------------
# Main Program: Input and Output
# --------------------------------

# Read space-separated integers from the user.
beans = list(map(int, input("Enter beans: ").split()))

# Call the function and display the result.
result = minimumRemoval(beans)

print("Minimum beans to remove:", result)
