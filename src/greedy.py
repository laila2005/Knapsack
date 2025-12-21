from .item import Item
from typing import List

def solve_knapsack_greedy(items: List[Item], capacity: int) -> (int, List[Item]):
    sorted_items = sorted(
        items,
        key=lambda item: item.value / item.weight if item.weight != 0 else float('inf'),
        reverse=True
    )

    total_value = 0
    total_weight = 0
    knapsack_items = []

    for item in sorted_items:
        if total_weight + item.weight <= capacity:
            knapsack_items.append(item)
            total_weight += item.weight
            total_value += item.value

    return total_value, knapsack_items

