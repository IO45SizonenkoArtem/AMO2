import time
import random


def shaker_sort_with_metrics(arr):

    data = arr.copy()
    n = len(data)
    left = 0
    right = n - 1
    operations = 0

    start_time = time.perf_counter()

    while left <= right:
        swapped = False

        for i in range(left, right):
            operations += 1
            if data[i] > data[i + 1]:
                data[i], data[i + 1] = data[i + 1], data[i]
                operations += 3
                swapped = True
        right -= 1

        if not swapped:
            break

        swapped = False
        for i in range(right, left, -1):
            operations += 1
            if data[i - 1] > data[i]:
                data[i - 1], data[i] = data[i], data[i - 1]
                operations += 3
                swapped = True
        left += 1

        if not swapped:
            break

    end_time = time.perf_counter()
    execution_time = end_time - start_time

    return data, execution_time, operations


def generate_test_arrays(start_size=1000, step=1000, count=10):
    arrays = []
    sizes = []
    current_size = start_size

    for _ in range(count):
        arr = [random.randint(0, 10000) for _ in range(current_size)]
        arrays.append(arr)
        sizes.append(current_size)
        current_size += step

    return sizes, arrays