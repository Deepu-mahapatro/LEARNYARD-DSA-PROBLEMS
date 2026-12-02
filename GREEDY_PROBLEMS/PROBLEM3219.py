#MINIMUM COST FOR CUTTING CAKE II

def minimumCost(m, n, horizontalCut, verticalCut):

    # Sort cutting costs in descending order
    horizontalCut.sort(reverse=True)
    verticalCut.sort(reverse=True)

    # Initially, the cake has one horizontal and vertical piece
    h_pieces = 1
    v_pieces = 1

    # Pointers for horizontal and vertical cuts
    i = 0
    j = 0

    # Store the minimum total cost
    total_cost = 0

    # Process both horizontal and vertical cuts
    while i < m - 1 and j < n - 1:

        # Choose the more expensive cut first
        if horizontalCut[i] >= verticalCut[j]:

            # Horizontal cut affects all vertical pieces
            total_cost += horizontalCut[i] * v_pieces

            h_pieces += 1
            i += 1

        else:

            # Vertical cut affects all horizontal pieces
            total_cost += verticalCut[j] * h_pieces

            v_pieces += 1
            j += 1

    # Process remaining horizontal cuts
    while i < m - 1:
        total_cost += horizontalCut[i] * v_pieces
        h_pieces += 1
        i += 1

    # Process remaining vertical cuts
    while j < n - 1:
        total_cost += verticalCut[j] * h_pieces
        v_pieces += 1
        j += 1

    return total_cost


# Driver code
m = 3
n = 2

horizontalCut = [1, 3]
verticalCut = [5]

result = minimumCost(m, n, horizontalCut, verticalCut)

print("Minimum Cost:", result)