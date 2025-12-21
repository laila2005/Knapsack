from .item import Item
from typing import List

def solve_knapsack_dynamic_programming(items: List[Item], capacity: int) -> (int, List[Item]):
    num_items = len(items)
    
    dp_table = [[0 for _ in range(capacity + 1)] for _ in range(num_items + 1)]

    for i in range(1, num_items + 1):
        current_item = items[i - 1]
        for w in range(1, capacity + 1):
            if current_item.weight > w:
                dp_table[i][w] = dp_table[i - 1][w]
            else:
                value_without_item = dp_table[i - 1][w]
                value_with_item = current_item.value + dp_table[i - 1][w - current_item.weight]
                
                dp_table[i][w] = max(value_without_item, value_with_item)

    max_value = dp_table[num_items][capacity]

    knapsack_items = []
    remaining_capacity = capacity
    for i in range(num_items, 0, -1):
        if dp_table[i][remaining_capacity] != dp_table[i - 1][remaining_capacity]:
            current_item = items[i - 1]
            knapsack_items.append(current_item)
            remaining_capacity -= current_item.weight
    
    knapsack_items.reverse()

    return max_value, knapsack_items