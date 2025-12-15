# main.py

import json
import time
from typing import List, Dict, Any

# Import the algorithm functions from the 'src' directory
from src.item import Item
from src.brute_force import solve_knapsack_brute_force
from src.greedy import solve_knapsack_greedy
from src.dynamic_programming import solve_knapsack_dynamic_programming

def load_dataset(file_path: str) -> (int, List[Item]):
    """
    Loads a dataset from a JSON file.

    Args:
        file_path (str): The path to the JSON dataset file.

    Returns:
        A tuple containing:
        - The knapsack capacity (int).
        - A list of Item objects (List[Item]).
    """
    try:
        with open(file_path, 'r') as f:
            data = json.load(f)
        
        capacity = data['capacity']
        items = [Item(item['name'], item['weight'], item['value']) for item in data['items']]
        
        return capacity, items
    except FileNotFoundError:
        print(f"Error: The file at {file_path} was not found.")
        return 0, []
    except KeyError:
        print(f"Error: The JSON file {file_path} is missing 'capacity' or 'items' key.")
        return 0, []

def run_and_measure(solver_function, items: List[Item], capacity: int) -> (float, int, List[Item]):
    """
    Runs a given solver function and measures its execution time and result.

    Args:
        solver_function: The knapsack solver function to execute.
        items (List[Item]): The list of items for the problem.
        capacity (int): The knapsack capacity.

    Returns:
        A tuple containing:
        - Execution time in seconds (float).
        - The total value found by the solver (int).
        - The list of items selected by the solver (List[Item]).
    """
    start_time = time.time()
    value, selected_items = solver_function(items, capacity)
    end_time = time.time()
    
    execution_time = end_time - start_time
    return execution_time, value, selected_items

def print_results(algorithm_name: str, time: float, value: int, items: List[Item]):
    """Nicely formats and prints the results for a single algorithm."""
    print(f"--- {algorithm_name} ---")
    print(f"Execution Time: {time:.6f} seconds")
    print(f"Total Value: {value}")
    # To keep the output clean, we'll just show the names of the items.
    item_names = sorted([item.name for item in items])
    print(f"Selected Items ({len(item_names)}): {', '.join(item_names) if item_names else 'None'}")
    print("-" * (len(algorithm_name) + 8))
    print() # Add a blank line for spacing

def main():
    """
    The main function to execute the comparison of knapsack algorithms.
    """
    # List of dataset files to test
    dataset_files = [
        'data/small_dataset.json',
        'data/medium_dataset.json',
        'data/large_dataset.json'
    ]

    for dataset_file in dataset_files:
        print("="*50)
        print(f"Analyzing Dataset: {dataset_file}")
        print("="*50)

        capacity, items = load_dataset(dataset_file)
        if not items:
            continue # Skip if dataset failed to load

        # --- Run Greedy Algorithm ---
        greedy_time, greedy_value, greedy_items = run_and_measure(solve_knapsack_greedy, items, capacity)
        print_results("Greedy Algorithm", greedy_time, greedy_value, greedy_items)

        # --- Run Dynamic Programming Algorithm ---
        dp_time, dp_value, dp_items = run_and_measure(solve_knapsack_dynamic_programming, items, capacity)
        print_results("Dynamic Programming", dp_time, dp_value, dp_items)

        # --- Run Brute-Force Algorithm (with a safety check) ---
        # The brute-force algorithm is very slow for more than ~20 items.
        # We add a check to avoid running it on large datasets.
        if len(items) <= 20:
            bf_time, bf_value, bf_items = run_and_measure(solve_knapsack_brute_force, items, capacity)
            print_results("Brute-Force (Recursive)", bf_time, bf_value, bf_items)
        else:
            print("--- Brute-Force (Recursive) ---")
            print("Skipped: Dataset is too large for brute-force execution.")
            print("-------------------------------")
            print()

if __name__ == "__main__":
    main()

