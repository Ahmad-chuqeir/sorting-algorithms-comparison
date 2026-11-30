# HeapSort vs. PowerSort

A Python study project based on algorithmics coursework at HTW Dresden. The goal is to compare a heap-based sorting algorithm with an adaptive merge-based sorting algorithm on different input distributions.

## Algorithms

- **HeapSort:** builds a max-heap and repeatedly moves the maximum to its final position. Worst-case time: O(n log n); auxiliary space: O(1).
- **PowerSort:** detects natural sorted runs and uses the binary positions of adjacent run midpoints to determine the merge order. This educational implementation uses temporary lists for merging. Worst-case time: O(n log n); best-case time: O(n) for sorted input; auxiliary space: O(n).

## Run the project

Python 3. No external dependencies for sorting, testing or benchmarking. Install Matplotlib only for plotting.

```bash
python -m unittest -v
python vergleich.py
python -m pip install -r requirements.txt
python plot_results.py
```

## Benchmark

Both algorithms receive copies of the same input. Input sizes: 1,000, 10,000 and 100,000 elements. Five repetitions per size and input type, with median wall-clock time in milliseconds. Random seed: 42. Each result is checked against Python's `sorted()`.

The included CSV and charts are newly generated example measurements, not historical measurements from the university lab. Results depend on hardware, Python version and implementation details; they are not a universal ranking of the algorithms.

### Random input
![Random input](figures/random.png)

### Sorted input
![Sorted input](figures/sorted.png)

### Partially sorted input
![Partially sorted input](figures/partially_sorted.png)

## Files

- `heapsort.py`: HeapSort implementation
- `powersort.py`: educational PowerSort implementation
- `vergleich.py`: benchmark and correctness checks
- `test_sorting.py`: unit tests
- `plot_results.py`: visualization
- `results.csv`: example benchmark data
- `figures/`: benchmark charts

## Project status

Reconstructed and tested Python implementation based on earlier coursework. Review and reproduce the results locally before presenting this project as your own work.
