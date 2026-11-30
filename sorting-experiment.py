import random
import time
import csv
import matplotlib.pyplot as plt

# 1. Insertion Sort
def insertion_sort(arr):
    comparisons = 0
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if arr[j] > key:
                arr[j + 1] = arr[j]
                j -= 1
            else:
                break
        arr[j + 1] = key
    return comparisons

# 2. Merge Sort
def merge_sort(arr):
    comparisons = [0]

    def _merge_sort(a):
        if len(a) <= 1:
            return a
        mid = len(a) // 2
        left = _merge_sort(a[:mid])
        right = _merge_sort(a[mid:])
        return _merge(left, right)

    def _merge(left, right):
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            comparisons[0] += 1
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        result.extend(left[i:])
        result.extend(right[j:])
        return result

    _merge_sort(arr)
    return comparisons[0]

# 3. Quick Sort (Iterative to avoid RecursionError on sorted/descending lists)
def quick_sort(arr):
    comparisons = 0
    if len(arr) <= 1:
        return comparisons

    stack = [(0, len(arr) - 1)]
    while stack:
        low, high = stack.pop()
        if low < high:
            pivot = arr[high]
            i = low - 1
            for j in range(low, high):
                comparisons += 1
                if arr[j] <= pivot:
                    i += 1
                    arr[i], arr[j] = arr[j], arr[i]
            arr[i + 1], arr[high] = arr[high], arr[i + 1]
            p = i + 1

            if p - 1 > low:
                stack.append((low, p - 1))
            if p + 1 < high:
                stack.append((p + 1, high))
    return comparisons

# Generate test lists
def generate_data(size, input_type):
    if input_type == "Ascending":
        return list(range(size))
    elif input_type == "Descending":
        return list(range(size, 0, -1))
    else:  # Random or Few_Items
        rng = random.Random(42)  # Fixed seed for reproducibility
        return [rng.randint(1, size * 10) for _ in range(size)]

def run_experiments():
    algorithms = {
        "Insertion Sort": insertion_sort,
        "Merge Sort": merge_sort,
        "Quick Sort": quick_sort
    }

    configs = {
        "Random": [500, 1000, 2000, 3000, 4000, 5000],
        "Ascending": [500, 1000, 2000, 3000, 4000, 5000],
        "Descending": [500, 1000, 2000, 3000, 4000, 5000],
        "Few_Items": [10, 20, 50, 100]
    }

    rows = []

    for input_type, sizes in configs.items():
        print(f"Running {input_type} tests...")
        times = {name: [] for name in algorithms}
        comps = {name: [] for name in algorithms}

        for size in sizes:
            base_data = generate_data(size, input_type)
            for name, func in algorithms.items():
                arr = base_data.copy()
                start = time.perf_counter()
                c = func(arr)
                end = time.perf_counter()
                elapsed_ms = (end - start) * 1000.0

                times[name].append(elapsed_ms)
                comps[name].append(c)
                rows.append([input_type, size, name, round(elapsed_ms, 4), c])

        # Plot 1: Running Time (ms)
        plt.figure(figsize=(8, 5))
        for name in algorithms:
            plt.plot(sizes, times[name], marker='o', label=name)
        plt.title(f"Running Time vs. Input Size ({input_type} List)")
        plt.xlabel("Input Size (n)")
        plt.ylabel("Running Time (ms)")
        plt.legend()
        plt.grid(True)
        plt.tight_layout()
        plt.savefig(f"time_{input_type.lower()}.png", dpi=150)
        plt.close()

        # Plot 2: Comparison Count
        plt.figure(figsize=(8, 5))
        for name in algorithms:
            plt.plot(sizes, comps[name], marker='o', label=name)
        plt.title(f"Number of Comparisons vs. Input Size ({input_type} List)")
        plt.xlabel("Input Size (n)")
        plt.ylabel("Number of Comparisons")
        plt.legend()
        plt.grid(True)
        plt.tight_layout()
        plt.savefig(f"comparisons_{input_type.lower()}.png", dpi=150)
        plt.close()

    # Save raw data to CSV
    with open("results.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["InputType", "Size", "Algorithm", "Time_ms", "Comparisons"])
        writer.writerows(rows)

    print("\nDone! Generated results.csv and 8 PNG graphs in this folder.")

if __name__ == "__main__":
    run_experiments()