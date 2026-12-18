import random
import time


def selection_sort(arr):
    """Task 3: Selection Sort - O(n^2) all cases | Space: O(1) | Unstable"""
    a = arr.copy()
    n = len(a)
    comparisons = swaps = 0
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            comparisons += 1
            if a[j] < a[min_idx]:
                min_idx = j
        if min_idx != i:
            a[i], a[min_idx] = a[min_idx], a[i]
            swaps += 1
    return a, comparisons, swaps


def insertion_sort(arr):
    """Task 4: Insertion Sort - Best: O(n), Avg/Worst: O(n^2) | Space: O(1) | Stable"""
    a = arr.copy()
    comparisons = shifts = 0
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if a[j] > key:
                a[j + 1] = a[j]
                shifts += 1
                j -= 1
            else:
                break
        a[j + 1] = key
    return a, comparisons, shifts


def bubble_sort_conventional(arr):
    """Task 5a: Conventional Bubble Sort - O(n^2) all cases | Space: O(1) | Stable"""
    a = arr.copy()
    n = len(a)
    comparisons = swaps = 0
    for i in range(n - 1):
        for j in range(n - 1 - i):
            comparisons += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swaps += 1
    return a, comparisons, swaps


def bubble_sort_optimised(arr):
    """Task 5b: Optimised Bubble Sort - Best: O(n), Avg/Worst: O(n^2) | Space: O(1) | Stable"""
    a = arr.copy()
    n = len(a)
    comparisons = swaps = 0
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            comparisons += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swaps += 1
                swapped = True
        if not swapped:
            break
    return a, comparisons, swaps


def merge_sort(arr):
    """Task 6a: Merge Sort (Divide & Conquer) - O(n log n) all cases | Space: O(n) | Stable"""
    if len(arr) <= 1:
        return arr.copy()
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def quick_sort(arr):
    """Task 6b: Quick Sort (Divide & Conquer) - Avg: O(n log n), Worst: O(n^2) | Unstable"""
    if len(arr) <= 1:
        return arr.copy()
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)


def heap_sort(arr):
    """Task 6c: Heap Sort - O(n log n) all cases | Space: O(1) | Unstable"""
    a = arr.copy()
    n = len(a)

    def heapify(size, root):
        largest = root
        l = 2 * root + 1
        r = 2 * root + 2
        if l < size and a[l] > a[largest]:
            largest = l
        if r < size and a[r] > a[largest]:
            largest = r
        if largest != root:
            a[root], a[largest] = a[largest], a[root]
            heapify(size, largest)

    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)
    for i in range(n - 1, 0, -1):
        a[i], a[0] = a[0], a[i]
        heapify(i, 0)
    return a


if __name__ == "__main__":
    data = [random.randint(1, 1000) for _ in range(200)]
    print("Benchmarking on random array of size", len(data))
    print("-" * 50)
    for name, fn in [
        ("Selection Sort", lambda d: selection_sort(d)[0]),
        ("Insertion Sort", lambda d: insertion_sort(d)[0]),
        ("Bubble (Conv.)", lambda d: bubble_sort_conventional(d)[0]),
        ("Bubble (Opt.)", lambda d: bubble_sort_optimised(d)[0]),
        ("Merge Sort", merge_sort),
        ("Quick Sort", quick_sort),
        ("Heap Sort", heap_sort),
    ]:
        start = time.perf_counter()
        res = fn(data)
        elapsed = (time.perf_counter() - start) * 1000
        assert res == sorted(data), f"{name} failed!"
        print(f"{name:18s}: {elapsed:.4f} ms")