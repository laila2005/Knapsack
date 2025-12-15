# src/brute_force.py

from .item import Item
from typing import List

def solve_knapsack_brute_force(items: List[Item], capacity: int) -> (int, List[Item]):
    """
    Solves the 0/1 knapsack problem using a brute-force recursive approach.

    This function explores every possible combination of items to find the
    combination with the maximum total value that fits within the capacity.

    Args:
        items (List[Item]): The list of items to choose from.
        capacity (int): The maximum weight the knapsack can hold.

    Returns:
        A tuple containing:
        - The maximum possible value (int).
        - The list of items that make up this value (List[Item]).
    """
    
    # We start the recursive process from the last item in the list.
    # This is a common way to structure the recursion.
    return _knapsack_recursive(items, capacity, len(items) - 1)


def _knapsack_recursive(items: List[Item], capacity: int, index: int) -> (int, List[Item]):
    """
    The helper recursive function that does the actual work.
    """
    # Base case: If we've run out of items or the knapsack has no capacity,
    # we can't add anything more.
    if index < 0 or capacity <= 0:
        return 0, []

    # Get the current item we are considering.
    current_item = items[index]

    # --- Decision 1: Don't include the current item ---
    # If we don't include the current item, the value and items are whatever
    # we get from solving the problem for the rest of the items.
    value_without_item, items_without_item = _knapsack_recursive(items, capacity, index - 1)

    # --- Decision 2: Try to include the current item ---
    # We can only include the item if its weight does not exceed the current capacity.
    if current_item.weight > capacity:
        # The item is too heavy, so we can't include it.
        # The result is the same as if we didn't include it.
        return value_without_item, items_without_item
    else:
        # If the item fits, we calculate the potential value if we *do* include it.
        # This is the item's value plus the best value we can get from the remaining
        # items and the remaining capacity.
        value_with_item_base, items_with_item_base = _knapsack_recursive(
            items, capacity - current_item.weight, index - 1
        )
        value_with_item = current_item.value + value_with_item_base
        
        # We need to construct the list of items for this choice.
        items_with_item = items_with_item_base + [current_item]

        # --- Compare and Return the Best Choice ---
        # Now, we compare the total value we get from including the item vs. not including it.
        if value_with_item > value_without_item:
            # Including the item was the better choice.
            return value_with_item, items_with_item
        else:
            # Not including the item was better (or equal).
            return value_without_item, items_without_item