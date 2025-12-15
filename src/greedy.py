# src/greedy.py

from .item import Item
from typing import List

def solve_knapsack_greedy(items: List[Item], capacity: int) -> (int, List[Item]):
    """
    Solves the 0/1 knapsack problem using a greedy approach.

    This method prioritizes items with the highest value-to-weight ratio.
    It's fast but does NOT guarantee the optimal solution for the 0/1 problem.

    Args:
        items (List[Item]): The list of items to choose from.
        capacity (int): The maximum weight the knapsack can hold.

    Returns:
        A tuple containing:
        - The total value of items selected (int).
        - The list of items selected (List[Item]).
    """
    # Step 1: Calculate the value-to-weight ratio for each item.
    # We use a lambda function as the key for sorting.
    # To avoid division by zero if an item has 0 weight, we handle that case.
    sorted_items = sorted(
        items,
        key=lambda item: item.value / item.weight if item.weight != 0 else float('inf'),
        reverse=True  # Sort in descending order (best ratios first)
    )

    total_value = 0
    total_weight = 0
    knapsack_items = []

    # Step 2: Iterate through the sorted items and add them to the knapsack.
    for item in sorted_items:
        # If the item fits into the remaining capacity...
        if total_weight + item.weight <= capacity:
            # ...add it to our knapsack.
            knapsack_items.append(item)
            total_weight += item.weight
            total_value += item.value

    return total_value, knapsack_items

