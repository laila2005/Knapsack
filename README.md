# Knapsack: three solvers for the 0/1 knapsack problem

A small Python project that implements three classic approaches to the 0/1 knapsack problem (brute force, greedy, dynamic programming) and a script that runs them on three JSON datasets and prints value, selected items and timing.

Pure Python 3 standard library. No dependencies to install. Developed and checked here with Python 3.13.

## What it does

Given a capacity and a list of items (name, weight, value), pick a subset with maximum total value whose total weight fits. Each item can be used at most once.

`main.py` loads `data/small_dataset.json` (5 items, capacity 15), `data/medium_dataset.json` (12 items, capacity 100) and `data/large_dataset.json` (20 items, capacity 250), runs each solver, and prints the total value, the selected item names and the elapsed time.

| Solver | File | Idea | Time | Extra space | Optimal? |
|---|---|---|---|---|---|
| Brute force | `src/brute_force.py` | Recursion: for each item, try "skip" and "take" | O(2^n) | O(n) recursion depth | Yes, in theory (see below: currently crashes) |
| Greedy | `src/greedy.py` | Sort by value/weight ratio, take whatever still fits | O(n log n) | O(n) | No |
| Dynamic programming | `src/dynamic_programming.py` | Bottom-up table `dp[i][w]`, then walk back to recover the items | O(n * W) | O(n * W) (full table) | Yes |

n is the number of items and W the capacity. The DP is pseudo-polynomial: it is fast for small integer capacities but its cost grows with the capacity value, not just the input size.

### Results you can reproduce

Total values produced by the greedy and DP solvers on the bundled datasets (from running the code):

| Dataset | Items | Capacity | Greedy value | DP value |
|---|---|---|---|---|
| small | 5 | 15 | 15 | 15 |
| medium | 12 | 100 | 555 | 625 |
| large | 20 | 250 | 1205 | 1215 |

So on the medium and large datasets the greedy heuristic is suboptimal, which is the expected trade-off for its speed. Timings are printed by `main.py` and vary by machine; no benchmark numbers are stored in the repo as measured results.

## How to run

```bash
git clone https://github.com/laila2005/Knapsack.git
cd Knapsack
python main.py
```

Run it from the repository root, because the dataset paths in `main.py` are relative. There are no command-line options; to try your own data, edit the `dataset_files` list in `main.py` or add a JSON file of the form:

```json
{ "capacity": 15, "items": [ { "name": "item_1", "weight": 12, "value": 4 } ] }
```

## What it cannot do (yet)

- **The brute-force solver currently crashes.** `src/brute_force.py` has a variable-name typo (`value_with_itemitem_base` / `s_with_item_base` are assigned but `value_with_item_base` / `items_with_item_base` are used), so any call that reaches the "take this item" branch raises `NameError`. Running `python main.py` therefore prints the greedy and DP results for the small dataset and then stops with a traceback; the medium and large datasets are never reached. Fixing the two names should resolve it, but that has not been done in this commit.
- **The brute-force size guard does not match the comment.** `main.py` runs brute force when `len(items) <= 20`, and the large dataset has exactly 20 items, so once the crash is fixed it will run (2^20 recursive branches) rather than be skipped.
- **`PROJECT_REPORT.md` is not backed by the code.** Its timing table is approximate (`~`) hand-written figures, and it says brute force is skipped on the large dataset and that the code has error handling and "comprehensive benchmarking"; none of that is reproduced by the code as it stands. Treat the table in this README as the verified one.
- **No tests.** There is no test suite and no check that the three solvers agree with each other.
- **Timing is a single run** measured with `time.time()`; there is no repetition, warm-up or averaging, so the numbers are only indicative.
- **Integer weights and capacity only.** The DP builds a table indexed by capacity, so non-integer or negative weights/capacity are not supported. Input validation is limited to a missing file or missing `capacity`/`items` keys.
- **Memory:** the DP keeps the whole (n+1) x (W+1) table, so very large capacities will use a lot of memory.
- `__pycache__` files are committed and there is no `.gitignore`.

## Project layout

```
main.py                         entry point: loads datasets, runs and times solvers
src/item.py                     Item(name, weight, value)
src/brute_force.py              recursive exhaustive search
src/greedy.py                   value/weight-ratio heuristic
src/dynamic_programming.py      bottom-up DP with item reconstruction
data/*.json                     small / medium / large test datasets
PROJECT_REPORT.md               course-style write-up (see caveats above)
```

## Credits

`PROJECT_REPORT.md` lists the team as laila mohamed, Meriam Shebl and Mohamed Beshry. The git history shows commits from Laila (laila2005) and one commit from another contributor (Mariam899776).
