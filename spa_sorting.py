# spa_sorting.py
# Unit-3 Assignment
# Sorting Performance Analyzer

import random
import time


# ---------------- Insertion Sort ----------------

def insertion_sort(arr):
    n = len(arr)

    for i in range(1, n):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j = j - 1

        arr[j + 1] = key

    return arr


# ---------------- Merge Sort ----------------

def merge(left, right):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):

        if left[i] <= right[j]:
            result.append(left[i])
            i += 1

        else:
            result.append(right[j])
            j += 1

    while i < len(left):
        result.append(left[i])
        i += 1

    while j < len(right):
        result.append(right[j])
        j += 1

    return result


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


# ---------------- Quick Sort ----------------

def partition(arr, low, high):
    pivot = arr[(low + high) // 2]

    i = low
    j = high

    while i <= j:

        while arr[i] < pivot:
            i += 1

        while arr[j] > pivot:
            j -= 1

        if i <= j:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
            j -= 1

    return i


def quick_sort(arr, low, high):
    if low < high:

        pi = partition(arr, low, high)

        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi, high)


# ---------------- Timing Function ----------------

def measure_time(sort_func, arr):
    temp = arr.copy()

    start = time.time()

    if sort_func == quick_sort:
        sort_func(temp, 0, len(temp) - 1)
    else:
        sort_func(temp)

    end = time.time()

    return round((end - start) * 1000, 3)


# ---------------- Dataset Generator ----------------

def generate_random(size):
    arr = []

    for i in range(size):
        arr.append(random.randint(1, 100000))

    return arr


def generate_sorted(size):
    arr = []

    for i in range(size):
        arr.append(i)

    return arr


def generate_reverse(size):
    arr = []

    for i in range(size, 0, -1):
        arr.append(i)

    return arr


# ---------------- Correctness Check ----------------

def check_sorting():
    arr = [5, 2, 9, 1, 5, 6]

    print("Original List:", arr)

    a = arr.copy()
    insertion_sort(a)
    print("Insertion Sort:", a)

    b = merge_sort(arr.copy())
    print("Merge Sort:", b)

    c = arr.copy()
    quick_sort(c, 0, len(c) - 1)
    print("Quick Sort:", c)


# ---------------- Main Program ----------------

if __name__ == "__main__":

    random.seed(10)

    print("----- Correctness Check -----")
    check_sorting()

    sizes = [1000, 5000, 10000]

    print("\n----- Timing Results (milliseconds) -----")

    for size in sizes:

        print("\nSize =", size)

        # Random Data
        arr = generate_random(size)

        t1 = measure_time(insertion_sort, arr)
        t2 = measure_time(merge_sort, arr)
        t3 = measure_time(quick_sort, arr)

        print("Random Data")
        print("Insertion Sort =", t1)
        print("Merge Sort     =", t2)
        print("Quick Sort     =", t3)

        # Sorted Data
        arr = generate_sorted(size)

        t1 = measure_time(insertion_sort, arr)
        t2 = measure_time(merge_sort, arr)
        t3 = measure_time(quick_sort, arr)

        print("\nSorted Data")
        print("Insertion Sort =", t1)
        print("Merge Sort     =", t2)
        print("Quick Sort     =", t3)

        # Reverse Data
        arr = generate_reverse(size)

        t1 = measure_time(insertion_sort, arr)
        t2 = measure_time(merge_sort, arr)
        t3 = measure_time(quick_sort, arr)

        print("\nReverse Data")
        print("Insertion Sort =", t1)
        print("Merge Sort     =", t2)
        print("Quick Sort     =", t3)

