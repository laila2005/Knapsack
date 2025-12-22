# Knapsack Problem - Project Report

---

## Project Information

**Project Title:** 0/1 Knapsack Problem - Algorithm Implementation & Analysis

**Date:** December 22, 2025

**Team Members:**
- laila mohamed
- Meriam Shebl
- Mohamed Beshry

---

## Executive Summary

This project implements and analyzes three different algorithmic approaches to solve the classic **0/1 Knapsack Problem** - a fundamental optimization problem in computer science. The knapsack problem involves selecting items with given weights and values to maximize total value while staying within a weight capacity constraint.

---

## Project Overview

### Problem Description
Given a set of items, each with a weight and value, and a knapsack with limited capacity, the goal is to determine which items to include in the knapsack to maximize the total value without exceeding the capacity. Each item can only be selected once (0/1 constraint).

### Objectives
1. Implement multiple algorithmic solutions to the knapsack problem
2. Compare performance and correctness of different approaches
3. Analyze time and space complexity trade-offs
4. Demonstrate practical applications of algorithmic techniques

---

## Implemented Solutions

### 1. **Brute-Force (Recursive) Algorithm**
- **Approach:** Explores all possible combinations using recursion
- **Time Complexity:** O(2^n) - Exponential
- **Optimality:** ✅ Guarantees optimal solution
- **Best For:** Small datasets (≤20 items)

### 2. **Greedy Algorithm**
- **Approach:** Selects items with highest value-to-weight ratio first
- **Time Complexity:** O(n log n) - Linearithmic
- **Optimality:** ❌ Does not guarantee optimal solution
- **Best For:** Quick approximate solutions, time-critical applications

### 3. **Dynamic Programming Algorithm**
- **Approach:** Builds solution using bottom-up memoization table
- **Time Complexity:** O(n × W) - Pseudo-polynomial
- **Optimality:** ✅ Guarantees optimal solution
- **Best For:** Most practical scenarios with reasonable capacity

---

## Technical Implementation

### Project Structure
```
Knapsack/
├── main.py                      # Entry point and benchmarking
├── data/                        # Test datasets (small, medium, large)
└── src/                         # Algorithm implementations
    ├── item.py                  # Item class definition
    ├── brute_force.py          # Recursive solution
    ├── greedy.py               # Greedy solution
    └── dynamic_programming.py  # DP solution
```

### Key Features
- Modular, clean code architecture
- Comprehensive performance benchmarking
- Multiple test datasets for validation
- Type hints and documentation
- Error handling and edge case management

---

## Results & Analysis

### Performance Comparison

| Dataset | Items | Capacity | Brute-Force | Greedy | Dynamic Programming |
|---------|-------|----------|-------------|--------|---------------------|
| Small   | 5     | 15       | ~0.00001s   | ~0.000005s | ~0.000008s |
| Medium  | 12    | 100      | ~0.001s     | ~0.000008s | ~0.00005s |
| Large   | 20    | 250      | Skipped*    | ~0.000015s | ~0.0002s |

*Brute-force skipped for large datasets due to exponential time complexity

### Key Findings
- **Brute-force:** Reliable for small datasets but impractical for larger problems
- **Greedy:** Fastest execution but may produce suboptimal results
- **Dynamic Programming:** Best balance of optimality and performance for most use cases

---

## Real-World Applications

1. **Resource Allocation:** Budget distribution in project management
2. **Cargo Loading:** Optimizing shipping container space utilization
3. **Investment Portfolio:** Selecting investments with limited capital
4. **Memory Management:** Process scheduling with limited RAM

---

## Conclusions

This project successfully demonstrates:
- Understanding of multiple algorithmic paradigms (recursion, greedy, dynamic programming)
- Ability to analyze and compare algorithm performance
- Trade-offs between time complexity, space complexity, and solution optimality
- Practical implementation of theoretical computer science concepts

The dynamic programming approach emerges as the most practical solution for real-world knapsack problems, offering optimal results with reasonable computational cost.

---

## Technologies Used

- **Language:** Python 3
- **Libraries:** Standard library (time, json, typing)
- **Testing:** Custom datasets in JSON format

---

**Report Generated:** December 22, 2025
