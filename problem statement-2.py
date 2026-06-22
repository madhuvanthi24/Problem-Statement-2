import time

# Binary Search
def binary_search(arr, key):
    low = 0
    high = len(arr) - 1
    comparisons = 0

    while low <= high:
        mid = (low + high) // 2
        comparisons += 1

        if arr[mid] == key:
            return comparisons
        elif arr[mid] < key:
            low = mid + 1
        else:
            high = mid - 1

    return comparisons


# Interpolation Search
def interpolation_search(arr, key):
    low = 0
    high = len(arr) - 1
    comparisons = 0

    while low <= high and key >= arr[low] and key <= arr[high]:

        if low == high:
            comparisons += 1
            return comparisons

        pos = low + ((high - low) * (key - arr[low])) // (arr[high] - arr[low])

        comparisons += 1

        if arr[pos] == key:
            return comparisons
        elif arr[pos] < key:
            low = pos + 1
        else:
            high = pos - 1

    return comparisons


sizes = [1000, 5000, 10000, 50000, 100000]

print("\nComparison of Binary Search and Interpolation Search")
print("-" * 75)
print("Size\tBinary Time(µs)\tBinary Comp\tInterp Time(µs)\tInterp Comp")
print("-" * 75)

for size in sizes:
    arr = list(range(size))
    key = arr[size // 2]

    start = time.perf_counter()
    b_comp = binary_search(arr, key)
    b_time = (time.perf_counter() - start) * 1000000

    start = time.perf_counter()
    i_comp = interpolation_search(arr, key)
    i_time = (time.perf_counter() - start) * 1000000

    print(f"{size}\t{b_time:.2f}\t\t{b_comp}\t\t{i_time:.2f}\t\t{i_comp}")

print("\nTime Complexity:")
print("Binary Search      : O(log n)")
print("Interpolation Search: O(log log n) average, O(n) worst")

print("\nSpace Complexity:")
print("Binary Search      : O(1)")
print("Interpolation Search: O(1)")
