import random
import time
import matplotlib.pyplot as plt
import streamlit as st

# Page configuration
st.set_page_config(page_title="CISC 121 Algorithm Visualizer", layout="wide")
st.title("Interactive Sorting & Searching Simulator")
st.markdown("Explore how classic computer science algorithms work step-by-step.")

# --- Sidebar Controls ---
st.sidebar.header("Simulation Controls")
algorithm = st.sidebar.selectbox(
    "Choose an Algorithm",
    ["Bubble Sort", "Selection Sort", "Binary Search"]
)

input_mode = st.sidebar.radio("Data Input Method", ["Generate Random Array", "Custom List"])

if input_mode == "Generate Random Array":
    array_size = st.sidebar.slider("Array Size", min_value=5, max_value=25, value=12)
    if (
        "data" not in st.session_state
        or len(st.session_state.data) != array_size
        or st.sidebar.button("Generate New Array")
    ):
        st.session_state.data = [random.randint(5, 100) for _ in range(array_size)]
    arr = st.session_state.data.copy()
else:
    custom_input = st.sidebar.text_input(
        "Enter comma-separated numbers",
        "42, 15, 8, 73, 29, 55, 12"
    )
    try:
        parsed = [int(x.strip()) for x in custom_input.split(",") if x.strip()]
        if not parsed:
            st.warning("List was empty; using default sample numbers.")
            arr = [10, 20, 30]
        else:
            arr = parsed
    except ValueError:
        st.error("Please enter valid integers separated by commas.")
        arr = [10, 20, 30]

speed = st.sidebar.slider(
    "Animation Delay (seconds)",
    min_value=0.05,
    max_value=0.75,
    value=0.15,
    step=0.05
)

target = None
if algorithm == "Binary Search":
    arr = sorted(arr)
    st.info("Note: Binary Search automatically sorts the input list first.")
    default_target = int(arr[len(arr) // 2]) if arr else 10
    target = int(st.sidebar.number_input("Target Value to Search For", value=default_target, step=1))

# --- Placeholders & Drawing Helper ---
plot_placeholder = st.empty()
status_placeholder = st.empty()


def draw_bars(data, color_map, title="", status=""):
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.bar(range(len(data)), data, color=color_map)
    ax.set_xticks(range(len(data)))
    ax.set_xticklabels(data)
    ax.set_ylim(0, max(data) + 15 if data else 100)
    ax.set_title(title)
    plot_placeholder.pyplot(fig)
    plt.close(fig)
    if status:
        status_placeholder.info(status)


# --- Algorithm Implementations ---
def visualize_bubble_sort(data):
    n = len(data)
    steps = 0
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            steps += 1
            colors = ["skyblue"] * n
            colors[j] = "crimson"
            colors[j + 1] = "orange"
            for k in range(n - i, n):
                colors[k] = "mediumseagreen"

            draw_bars(
                data,
                colors,
                f"Step {steps}: Comparing {data[j]} and {data[j + 1]}",
                f"Pass {i + 1} | Comparing index {j} ({data[j]}) and index {j + 1} ({data[j + 1]})"
            )
            time.sleep(speed)

            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
                swapped = True
                colors_after = ["skyblue"] * n
                colors_after[j] = "gold"
                colors_after[j + 1] = "gold"
                for k in range(n - i, n):
                    colors_after[k] = "mediumseagreen"
                draw_bars(
                    data,
                    colors_after,
                    f"Step {steps}: Swapped to {data[j]} and {data[j + 1]}",
                    f"Swapped values at indices {j} and {j + 1}."
                )
                time.sleep(speed * 0.6)

        if not swapped:
            break

    draw_bars(
        data,
        ["mediumseagreen"] * n,
        f"Sorted in {steps} comparisons!",
        "Simulation complete: array is sorted."
    )


def visualize_selection_sort(data):
    n = len(data)
    steps = 0
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            steps += 1
            colors = ["skyblue"] * n
            for k in range(i):
                colors[k] = "mediumseagreen"
            colors[min_idx] = "gold"
            colors[j] = "crimson"

            draw_bars(
                data,
                colors,
                f"Step {steps}: Scanning for minimum (Current min: {data[min_idx]})",
                f"Pass {i + 1} | Checking index {j} ({data[j]}) against current minimum {data[min_idx]} at index {min_idx}."
            )
            time.sleep(speed)

            if data[j] < data[min_idx]:
                min_idx = j

        if min_idx != i:
            data[i], data[min_idx] = data[min_idx], data[i]

        colors_placed = ["skyblue"] * n
        for k in range(i + 1):
            colors_placed[k] = "mediumseagreen"
        draw_bars(
            data,
            colors_placed,
            f"Placed {data[i]} at sorted position {i}",
            f"Index {i} is now in its final sorted position."
        )
        time.sleep(speed * 0.6)

    draw_bars(
        data,
        ["mediumseagreen"] * n,
        f"Sorted in {steps} comparisons!",
        "Simulation complete: array is sorted."
    )


def visualize_binary_search(data, target_val):
    low, high = 0, len(data) - 1
    steps = 0
    while low <= high:
        steps += 1
        mid = (low + high) // 2
        colors = ["lightgray"] * len(data)
        for idx in range(low, high + 1):
            colors[idx] = "skyblue"
        colors[mid] = "orange"

        draw_bars(
            data,
            colors,
            f"Step {steps}: Checking midpoint index {mid} (Value: {data[mid]})",
            f"Search range [{low}..{high}] | Midpoint index {mid} has value {data[mid]} (Target: {target_val})."
        )
        time.sleep(speed * 1.5)

        if data[mid] == target_val:
            colors[mid] = "mediumseagreen"
            draw_bars(
                data,
                colors,
                f"Found {target_val} at index {mid} in {steps} steps!",
                f"Success: Target {target_val} found at index {mid}."
            )
            return
        elif data[mid] < target_val:
            low = mid + 1
        else:
            high = mid - 1

    draw_bars(
        data,
        ["crimson"] * len(data),
        f"{target_val} not found after {steps} steps.",
        f"Target {target_val} is not present in the list."
    )


# --- Main Layout & Execution ---
col1, col2 = st.columns([3, 1])

with col2:
    st.subheader("Complexity Guide")
    if algorithm == "Bubble Sort":
        st.write("**Worst-Case Time:** $O(n^2)$")
        st.write("**Space Complexity:** $O(1)$ (In-place)")
    elif algorithm == "Selection Sort":
        st.write("**Worst-Case Time:** $O(n^2)$")
        st.write("**Space Complexity:** $O(1)$ (In-place)")
    elif algorithm == "Binary Search":
        st.write("**Worst-Case Time:** $O(\\log n)$")
        st.write("**Space Complexity:** $O(1)$")

with col1:
    if arr:
        draw_bars(arr, ["skyblue"] * len(arr), "Initial Array State", "Ready to run simulation.")
        if st.button("Start Simulation", type="primary"):
            if algorithm == "Bubble Sort":
                visualize_bubble_sort(arr.copy())
            elif algorithm == "Selection Sort":
                visualize_selection_sort(arr.copy())
            elif algorithm == "Binary Search":
                visualize_binary_search(arr.copy(), target)

# --- Algorithm Pseudocode Expander ---
st.markdown("---")
with st.expander("View Algorithm Pseudocode"):
    if algorithm == "Bubble Sort":
        st.code(
            """
function bubble_sort(arr):
    n = length(arr)
    for i from 0 to n - 1:
        for j from 0 to n - i - 2:
            if arr[j] > arr[j + 1]:
                swap(arr[j], arr[j + 1])
    return arr
            """,
            language="text",
        )
    elif algorithm == "Selection Sort":
        st.code(
            """
function selection_sort(arr):
    n = length(arr)
    for i from 0 to n - 1:
        min_idx = i
        for j from i + 1 to n - 1:
            if arr[j] < arr[min_idx]:
                min_idx = j
        swap(arr[i], arr[min_idx])
    return arr
            """,
            language="text",
        )
    elif algorithm == "Binary Search":
        st.code(
            """
function binary_search(arr, target):
    low = 0
    high = length(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
            """,
            language="text",
        )
