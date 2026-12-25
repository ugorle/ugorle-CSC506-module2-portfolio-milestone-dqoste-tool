# 🚀 Database Query Optimizer & Search Telemetry Engine

A Python benchmarking suite and interactive Streamlit dashboard comparing 🐢 **Linear Search** ($O(n)$) and ⚡ **Binary Search** ($O(\log n)$) across varying dataset cardinalities ($n \in \{100, 1{,}000, 10{,}000, 100{,}000\}$).

---

## 🗂️ Project Structure

```text
query-optimizer-telemetry/
├── pytest.ini                      # Pytest root path configuration
├── README.md                       # Project architecture, setup, and deliverable index
├── src/
│   ├── __init__.py                 # Package initializer
│   ├── linear_search.py            # [Deliverable 1] Sequential scan with comparison counter
│   ├── binary_search.py            # [Deliverable 2] Iterative binary search with sorted guard
│   ├── benchmark.py                # High-resolution nanosecond benchmarking engine
│   └── app.py                      # Interactive Streamlit GUI & Plotly Big-O telemetry
├── tests/
│   └── test_algorithms.py          # Pytest unit test suite verifying edge cases & guards
└── docs/
    ├── benchmark_results.csv       # [Deliverable 3] Raw empirical timing & comparison data
    ├── technical_analysis.md       # [Deliverable 4] APA 7 asymptotic & hardware analysis
    ├── recommendation_guide.md     # [Deliverable 6] Standalone algorithm selection guide
    └── screenshots/                # [Deliverable 5] UI execution & benchmark captures
```

---

## 📦 Deliverables Index

| # | 📌 Deliverable | 📄 Location |
|---|---|---|
| 1️⃣ | 🐢 Linear search with comparison counter | `src/linear_search.py` |
| 2️⃣ | ⚡ Iterative binary search with sorted guard | `src/binary_search.py` |
| 3️⃣ | 📊 Raw empirical timing and comparison data | `docs/benchmark_results.csv` |
| 4️⃣ | 🔬 APA 7 asymptotic and hardware analysis | `docs/technical_analysis.md` |
| 5️⃣ | 📸 UI execution and benchmark captures | `docs/screenshots/` |
| 6️⃣ | 🧭 Standalone algorithm selection guide | `docs/recommendation_guide.md` |

---

## 🧩 Supporting Components

| 🛠️ Component | 📄 File | 📝 Purpose |
|---|---|---|
| ⏱️ Benchmark engine | `src/benchmark.py` | High-resolution nanosecond benchmarking |
| 📈 Dashboard | `src/app.py` | Interactive Streamlit GUI with Plotly Big-O telemetry |
| ✅ Tests | `tests/test_algorithms.py` | Pytest suite verifying edge cases and guards |
| ⚙️ Config | `pytest.ini` | Pytest root path configuration |
