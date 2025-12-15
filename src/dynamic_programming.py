# src/dynamic_programming.py

from .item import Item
from typing import List

def solve_knapsack_dynamic_programming(items: List[Item], capacity: int) -> (int, List[Item]):
    """
    Solves the 0/1 knapsack problem using dynamic programming.

    This method builds a table to store the best possible value for every
    sub-problem (i.e., for every capacity up to the max, using a subset of items).
    It guarantees the optimal solution.

    Args:
        items (List[Item]): The list of items to choose from.
        capacity (int): The maximum weight the knapsack can hold.

    Returns:
        A tuple containing:
        - The maximum possible value (int).
        - The list of items that make up this value (List[Item]).
    """
    num_items = len(items)
    
    # Create a 2D table (a list of lists) to store our results.
    # dp_table[i][w] will store the max value using the first 'i' items with capacity 'w'.
    # Initialize all values to 0.
    dp_table = [[0 for _ in range(capacity + 1)] for _ in range(num_items + 1)]

    # Step 1: Fill the DP table.
    # Iterate through each item (rows).
    for i in range(1, num_items + 1):
        # The current item is at index i-1 in the original list.
        current_item = items[i - 1]
        # Iterate through each possible capacity (columns).
        for w in range(1, capacity + 1):
            # If the current item's weight is more than the current capacity 'w',
            # we can't include it. So, the best we can do is the same as the
            # best we could do without this item.
            if current_item.weight > w:
                dp_table[i][w] = dp_table[i - 1][w]
            else:
                # If the item fits, we have a choice:
                # 1. Don't include the item: The value is dp_table[i-1][w].
                # 2. Include the item: The value is the item's value plus the best
                #    value for the remaining capacity (w - current_item.weight).
                value_without_item = dp_table[i - 1][w]
                value_with_item = current_item.value + dp_table[i - 1][w - current_item.weight]
                
                # We take the maximum of these two choices.
                dp_table[i][w] = max(value_without_item, value_with_item)

    # The bottom-right cell contains the maximum possible value.
    max_value = dp_table[num_items][capacity]

    # Step 2: Backtrack to find which items were included.
    # We start from the bottom-right of the table and work our way up.
    knapsack_items = []
    remaining_capacity = capacity
    for i in range(num_items, 0, -1):
        # If the value in the cell above is different, it means the current item
        # was included in the optimal solution for this subproblem.
        if dp_table[i][remaining_capacity] != dp_table[i - 1][remaining_capacity]:
            current_item = items[i - 1]
            knapsack_items.append(current_item)
            remaining_capacity -= current_item.weight
    
    # The items were added in reverse order, so we reverse the list at the end.
    knapsack_items.reverse()

    return max_value, knapsack_items