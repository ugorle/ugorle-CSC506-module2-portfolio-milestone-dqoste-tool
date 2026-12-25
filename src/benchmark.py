import random
import statistics
import time
import csv
from linear_search import linear_search
from binary_search import binary_search

def run_benchmarks(sizes=[100, 1000, 10000, 100000], trials=500):
    results = []

    for n in sizes:
        # Generate deterministic dataset for reproducibility
        random.seed(42)
        unsorted_data = [random.randint(1, n * 10) for _ in range(n)]
        sorted_data = sorted(unsorted_data)
        
        # Worst-case target (guaranteed not in dataset)
        worst_case_target = -1

        lin_times, bin_times = [], []
        lin_comps, bin_comps = 0, 0

        for _ in range(trials):
            # Measure Linear Search
            t0 = time.perf_counter_ns()
            _, lin_comps = linear_search(unsorted_data, worst_case_target)
            t1 = time.perf_counter_ns()
            lin_times.append(t1 - t0)

            # Measure Binary Search (disable runtime O(n) check during pure timing)
            t0 = time.perf_counter_ns()
            _, bin_comps = binary_search(sorted_data, worst_case_target, verify_sorted=False)
            t1 = time.perf_counter_ns()
            bin_times.append(t1 - t0)

        results.append({
            "Array Size (n)": n,
            "Linear Avg Time (ns)": round(statistics.mean(lin_times), 2),
            "Linear Comparisons": lin_comps,
            "Binary Avg Time (ns)": round(statistics.mean(bin_times), 2),
            "Binary Comparisons": bin_comps,
            "Speedup Factor": round(statistics.mean(lin_times) / statistics.mean(bin_times), 2)
        })

    # Export Deliverable 3 CSV
    with open("docs/benchmark_results.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)

    return results

if __name__ == "__main__":
    for row in run_benchmarks():
        print(row)
