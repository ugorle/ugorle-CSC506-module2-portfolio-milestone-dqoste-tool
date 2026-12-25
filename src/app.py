import random
import statistics
import time
import pandas as pd
import plotly.express as px
import streamlit as st

from linear_search import linear_search
from binary_search import binary_search, UnsortedDataError

st.set_page_config(
    page_title="Query Optimizer & Search Telemetry",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 Database Query Optimizer & Search Telemetry Engine")
st.markdown(
    "Interactive benchmark and execution engine comparing **Full Table Scans** ($O(n)$ Linear Search) "
    "against **Index Seeks** ($O(\\log n)$ Binary Search)."
)

# --- SIDEBAR CONTROLS ---
st.sidebar.header("⚙️ Dataset & Query Configuration")
dataset_size = st.sidebar.selectbox(
    "Select Dataset Cardinality (n)",
    options=[100, 1000, 10000, 50000],
    index=1
)

seed = st.sidebar.number_input("Random Seed (Reproducibility)", value=42, step=1)

# Generate deterministic dataset in session state
@st.cache_data
def generate_datasets(n: int, random_seed: int):
    random.seed(random_seed)
    unsorted_arr = [random.randint(1, n * 5) for _ in range(n)]
    sorted_arr = sorted(unsorted_arr)
    return unsorted_arr, sorted_arr

unsorted_data, sorted_data = generate_datasets(dataset_size, seed)

st.sidebar.markdown("---")
st.sidebar.subheader("Sample Values in Current Dataset")
st.sidebar.caption(f"First sorted element: `{sorted_data[0]}`")
st.sidebar.caption(f"Median element: `{sorted_data[dataset_size // 2]}`")
st.sidebar.caption(f"Last sorted element: `{sorted_data[-1]}`")

# --- TABS FOR CLEAN NAVIGATION ---
tab1, tab2 = st.tabs(["🎯 Interactive Query Execution", "📈 Empirical Big-O Telemetry"])

# ==========================================
# TAB 1: INTERACTIVE QUERY EXECUTION
# ==========================================
with tab1:
    st.subheader(f"Live Search Execution (n = {dataset_size:,} elements)")

    col_input1, col_input2 = st.columns([2, 1])
    with col_input1:
        target_val = st.number_input(
            "Enter Target Integer to Search:",
            value=int(sorted_data[dataset_size // 2]),
            step=1
        )
    with col_input2:
        data_state = st.radio(
            "Input Array Ordering:",
            options=["Sorted Array", "Unsorted Array"],
            help="Select 'Unsorted Array' to demonstrate Binary Search's precondition guard."
        )

    active_array = sorted_data if data_state == "Sorted Array" else unsorted_data

    with st.expander("Preview Active Dataset (First 25 Elements)"):
        st.code(str(active_array[:25]) + " ...", language="python")

    if st.button("Execute Query", type="primary"):
        col1, col2 = st.columns(2)

        # 1. Execute Linear Search
        with col1:
            st.markdown("### 1. Linear Search — $O(n)$")
            t0 = time.perf_counter_ns()
            lin_idx, lin_comps = linear_search(active_array, target_val)
            lin_time_ns = time.perf_counter_ns() - t0

            if lin_idx != -1:
                st.success(f"**Target Found** at Index `{lin_idx}`")
            else:
                st.warning("**Target Not Found** (Index `-1`)")

            m1, m2 = st.columns(2)
            m1.metric("Comparisons Made", f"{lin_comps:,}")
            m2.metric("Execution Latency", f"{lin_time_ns:,} ns")

        # 2. Execute Binary Search
        with col2:
            st.markdown("### 2. Binary Search — $O(\\log n)$")
            try:
                t0 = time.perf_counter_ns()
                bin_idx, bin_comps = binary_search(active_array, target_val, verify_sorted=True)
                bin_time_ns = time.perf_counter_ns() - t0

                if bin_idx != -1:
                    st.success(f"**Target Found** at Index `{bin_idx}`")
                else:
                    st.warning("**Target Not Found** (Index `-1`)")

                m3, m4 = st.columns(2)
                m3.metric("Comparisons Made", f"{bin_comps:,}")
                m4.metric("Execution Latency", f"{bin_time_ns:,} ns")

                if bin_comps > 0:
                    reduction = ((lin_comps - bin_comps) / lin_comps) * 100
                    st.info(f"⚡ Binary Search reduced comparisons by **{reduction:.2f}%**.")

            except UnsortedDataError as e:
                st.error(f"**Precondition Violation (`UnsortedDataError`):** {e}")
                st.caption("Binary search halts to prevent silent data corruption on unsorted inputs.")

# ==========================================
# TAB 2: EMPIRICAL BIG-O BENCHMARKING
# ==========================================
with tab2:
    st.subheader("Asymptotic Growth & Latency Benchmark")
    st.markdown(
        "Measures **worst-case** execution across `n = 100`, `1,000`, and `10,000` "
        "(searching for an absent target `-1` averaged over multiple trials)."
    )

    trials = st.slider("Number of Averaging Trials per Size", min_value=50, max_value=1000, value=300, step=50)

    if st.button("Run Benchmark Suite"):
        sizes = [100, 1000, 10000]
        records = []

        progress = st.progress(0)
        for idx, n in enumerate(sizes):
            u_arr, s_arr = generate_datasets(n, seed)
            worst_target = -1

            lin_times, bin_times = [], []
            lin_c, bin_c = 0, 0

            for _ in range(trials):
                t0 = time.perf_counter_ns()
                _, lin_c = linear_search(u_arr, worst_target)
                lin_times.append(time.perf_counter_ns() - t0)

                t0 = time.perf_counter_ns()
                _, bin_c = binary_search(s_arr, worst_target, verify_sorted=False)
                bin_times.append(time.perf_counter_ns() - t0)

            avg_lin = statistics.mean(lin_times)
            avg_bin = statistics.mean(bin_times)

            records.append({
                "Dataset Size (n)": n,
                "Linear Avg Time (ns)": round(avg_lin, 2),
                "Binary Avg Time (ns)": round(avg_bin, 2),
                "Linear Comparisons": lin_c,
                "Binary Comparisons": bin_c,
                "Speedup Factor": f"{round(avg_lin / avg_bin, 1)}x"
            })
            progress.progress((idx + 1) / len(sizes))

        df = pd.DataFrame(records)
        st.dataframe(df, use_container_width=True)

        # Plot 1: Execution Time Comparison
        df_time = df.melt(
            id_vars=["Dataset Size (n)"],
            value_vars=["Linear Avg Time (ns)", "Binary Avg Time (ns)"],
            var_name="Algorithm",
            value_name="Nanoseconds"
        )
        fig_time = px.line(
            df_time,
            x="Dataset Size (n)",
            y="Nanoseconds",
            color="Algorithm",
            markers=True,
            title="Wall-Clock Latency Growth: O(n) vs. O(log n)"
        )

        # Plot 2: Operation Count Comparison
        df_ops = df.melt(
            id_vars=["Dataset Size (n)"],
            value_vars=["Linear Comparisons", "Binary Comparisons"],
            var_name="Algorithm",
            value_name="Comparisons"
        )
        fig_ops = px.bar(
            df_ops,
            x=df_ops["Dataset Size (n)"].astype(str),
            y="Comparisons",
            color="Algorithm",
            barmode="group",
            title="Worst-Case Comparison Operations by Input Cardinality"
        )
        fig_ops.update_xaxes(title="Dataset Size (n)")

        c1, c2 = st.columns(2)
        c1.plotly_chart(fig_time, use_container_width=True)
        c2.plotly_chart(fig_ops, use_container_width=True)
