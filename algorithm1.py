"""
Name: Nithin Rajesh
Course: CPSC 335 - Spring 2026
Project 1 - Algorithm 1
"""

def min_swaps_couples(row):

    """

    row: List of integers representing people seated in order
    returns: Minimum number of swaps needed.

    """

    # n is always even, and represents total number of seats.
    n = len(row)
    swaps = 0

    # O(1) lookup to quickly find index of each person.
    position = {row[i]: i for i in range(n)}

    # Go through the row two seats at a time
    # Each pair of seats should contain 1 couple.
    for i in range(0, n, 2):
        first = row[i]

        # We can compute the correct partner using XOR operator.
        partner = first ^ 1

        # If partner is not sitting next to first person
        # We must swap.
        if row[i + 1] != partner:
            swaps += 1
            partner_index = position[partner]

            # Do swappage here, you don't need a temp variable, remember that.
            row[i + 1], row[partner_index] = row[partner_index], row[i + 1]

            # Update the positions after swap.
            position[row[partner_index]] = partner_index
            position[row[i + 1]] = i + 1

    return swaps

if __name__ == "__main__":
    print("Example 1: ", min_swaps_couples([0, 2, 1, 3]))
    print("Example 2: ", min_swaps_couples([3, 2, 0, 1]))