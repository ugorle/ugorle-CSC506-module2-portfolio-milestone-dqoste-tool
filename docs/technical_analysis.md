# 🔍 Asymptotic and Empirical Analysis of Linear and Binary Search Algorithms in Query Optimization

| | |
|---|---|
| 👤 **Author** | Mahesh Gorle |
| 🎓 **Course** | CSC506: Module 2 - Portfolio Milestone |
| 📅 **Date** | December 24, 2026 |

---

## 📝 Abstract

Efficient data retrieval is a foundational requirement in database management systems and high-throughput software engineering. This paper examines the theoretical time and space complexities, hardware-level execution trade-offs, and empirical performance of two core retrieval algorithms: **linear search** and **binary search**.

Using asymptotic Big-O analysis alongside micro-benchmarking across varying dataset cardinalities ($n \in \{100, 1{,}000, 10{,}000\}$), this study demonstrates how algorithmic efficiency scales with input growth. It also evaluates amortized sorting overhead and CPU cache locality to provide an actionable decision framework for selecting search strategies in production systems.

---

## 📈 Asymptotic Complexity Analysis

Evaluating algorithmic scalability requires characterizing execution behavior as input size $n$ approaches infinity, independent of underlying hardware architecture (Cormen et al., 2022).

### 🐢 Linear Search

Linear search executes a sequential scan across a collection from index $0$ to $n - 1$, comparing each element against a target value until a match is located or the collection is exhausted.

| Case | Complexity | Explanation |
|---|---|---|
| 🟢 **Best** | $\Omega(1)$ | The target is at the first memory address ($index = 0$), so exactly one comparison is needed regardless of dataset size. |
| 🟡 **Average** | $\Theta(n)$ | With a uniform distribution, the target is equally likely at any position. The expected number of comparisons is $\frac{n+1}{2}$, which simplifies to $\Theta(n)$ (Knuth, 1998). |
| 🔴 **Worst** | $O(n)$ | The target is at the final index ($n - 1$) or absent, forcing $n$ comparisons. |
| 💾 **Space** | $O(1)$ | Operates in place using a constant number of auxiliary variables. |

### ⚡ Binary Search

Binary search applies a divide-and-conquer strategy. It requires the input collection to stay **strictly sorted**. At each iteration, it evaluates the midpoint element and eliminates half of the remaining search space.

| Case | Complexity | Explanation |
|---|---|---|
| 🟢 **Best** | $\Omega(1)$ | The first midpoint matches the target. |
| 🟡 **Average / 🔴 Worst** | $\Theta(\log_2 n)$ / $O(\log_2 n)$ | The search space halves with every comparison (see below). |
| 💾 **Space (iterative)** | $O(1)$ | Constant memory. A recursive version adds $O(\log n)$ call-stack overhead. |

#### 🧮 Runtime derivation

The runtime follows the recurrence:

$$T(n) = T(n/2) + O(1)$$

Case 2 of the Master Theorem gives $T(n) = \Theta(\log n)$ (Cormen et al., 2022). In the worst case, binary search executes at most $\lfloor \log_2(n) \rfloor + 1$ comparisons.

> 📊 **Example:** For $n = 10{,}000$, binary search needs at most **14** comparisons versus **10,000** for linear search. That is a **99.86% reduction** in operations.

---

## ⚙️ Hardware and Systems-Level Trade-Offs

Asymptotic complexity alone does not determine wall-clock latency. Two architectural factors strongly influence real-world query performance.

### 🧹 Amortized Preprocessing Costs

Binary search cannot operate on unsorted data without violating correctness. In Python, sorting uses **Timsort**, a hybrid merge and insertion sort with worst-case time complexity $O(n \log n)$ (Peters, 2002).

For a single lookup ($k = 1$) on unsorted data, sorting plus binary search costs $O(n \log n + \log n) = O(n \log n)$. This is asymptotically slower than one $O(n)$ linear scan.

Binary search is a net win only when the sorting cost is amortized across $k$ queries, satisfying:

$$n\log_{2}(n) + k \cdot \log_{2}(n) < k \cdot n$$

### 🧠 CPU Cache Locality and Branch Prediction

On small datasets ($n \le 64$), linear search often beats binary search in physical execution time.

- 🚀 Modern processors prefetch contiguous cache lines into L1/L2 caches (Hennessy & Patterson, 2017). Linear search exploits this spatial locality.
- 💥 Binary search jumps across non-contiguous memory addresses, causing frequent cache misses and branch mispredictions until $n$ is large enough for logarithmic scaling to dominate.

---

## 🛠️ Engineering Recommendation Guide

Database query optimizers choose between full table scans (linear search) and index seeks (binary search / B-tree traversal) based on data state and workload patterns.

### 1️⃣ Choose Linear Search When

- 🔀 **Data is unsorted and query frequency is low ($k = 1$):** avoids the $O(n \log n)$ sorting penalty.
- 🔬 **Datasets are small ($n < 100$):** cache prefetching makes sequential scans faster than midpoint arithmetic.
- ✍️ **Workloads are write-heavy:** keeping a contiguous array sorted requires $O(n)$ element shifts per insertion, while appending to an unsorted list takes amortized $O(1)$.
- 🔗 **Data structures lack random access:** linked lists need $O(n)$ traversal to find midpoints, which cancels binary search's logarithmic advantage.

### 2️⃣ Choose Binary Search When

- 📚 **Data is pre-sorted or read-heavy ($k \gg 1$):** high query volume amortizes the indexing cost, giving sub-millisecond lookups at scale ($n \ge 1{,}000$).
- ⏱️ **Latency predictability is critical:** a guaranteed upper bound of $\lfloor \log_2(n) \rfloor + 1$ operations prevents tail-latency spikes in real-time systems.

### ✅ Quick Decision Table

| Situation | Best choice |
|---|---|
| Unsorted, one-off lookup | 🐢 Linear |
| Small dataset ($n < 100$) | 🐢 Linear |
| Write-heavy workload | 🐢 Linear |
| Linked list / no random access | 🐢 Linear |
| Sorted or read-heavy, many queries | ⚡ Binary |
| Strict latency bounds required | ⚡ Binary |

---

## 📚 References

1. Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022). *Introduction to algorithms* (4th ed.). MIT Press.
2. Hennessy, J. L., & Patterson, D. A. (2017). *Computer architecture: A quantitative approach* (6th ed.). Morgan Kaufmann.
3. Knuth, D. E. (1998). *The art of computer programming: Volume 3: Sorting and searching* (2nd ed.). Addison-Wesley Professional.
4. Peters, T. (2002). *Timsort description* (Objects/listsort.txt). Python Software Foundation. https://github.com/python/cpython/blob/main/Objects/listsort.txt
