from .item import Item
from typing import List

def solve_knapsack_brute_force(items: List[Item], capacity: int) -> (int, List[Item]):
    return _knapsack_recursive(items, capacity, len(items) - 1)


def _knapsack_recursive(items: List[Item], capacity: int, index: int) -> (int, List[Item]):
    if index < 0 or capacity <= 0:
        return 0, []

    current_item = items[index]

    value_without_item, items_without_item = _knapsack_recursive(items, capacity, index - 1)

    if current_item.weight > capacity:
        return value_without_item, items_without_item
    else:
        value_with_itemitem_base, s_with_item_base = _knapsack_recursive(
            items, capacity - current_item.weight, index - 1
        )
        value_with_item = current_item.value + value_with_item_base
        
        items_with_item = items_with_item_base + [current_item]

        if value_with_item > value_without_item:
            return value_with_item, items_with_item
        else:
            return value_without_item, items_without_item