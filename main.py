import random
import timeit


#    Алгорітми сортування

def insertion_sort(arr):
    """Сортування вставками"""
    a = arr.copy()
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


def merge(left, right):
    """Допоміжна функція для merge sort"""
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(arr):
    """Сортування злиттям"""
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


#    K-WAY MERGE 

def merge_two(a, b):
    result = []
    i = j = 0

    while i < len(a) and j < len(b):
        if a[i] < b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
    result.extend(a[i:])
    result.extend(b[j:])
    return result


def merge_k_lists(lists):
    if not lists:
        return []

    while len(lists) > 1:
        merged = merge_two(lists[0], lists[1])
        lists = [merged] + lists[2:]

    return lists[0]


#       БЕНЧМАРКіНГ

def generate_data(size):
    return [random.randint(0, 10_000) for _ in range(size)]


def run_benchmark():
    sizes = [1000, 5000, 10000]

    print("\n=== Порівняння алгоритмів сортування ===\n")

    for size in sizes:
        print(f"--- Розмір масиву: {size} ---")
        data = generate_data(size)

        t_sorted = timeit.timeit(lambda: sorted(data), number=5)
        t_sort = timeit.timeit(lambda: data.copy().sort(), number=5)
        t_merge = timeit.timeit(lambda: merge_sort(data), number=5)

        t_insert = timeit.timeit(lambda: insertion_sort(data), number=1)

        print(f"Timsort sorted():      {t_sorted:.6f} сек")
        print(f"Timsort list.sort():   {t_sort:.6f} сек")
        print(f"Merge sort:            {t_merge:.6f} сек")
        print(f"Insertion sort:        {t_insert:.6f} сек  (дуже повільний)")
        print()


#            MAIN

if __name__ == "__main__":

    run_benchmark()


    lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
    print("Приклад k-way merge:")
    print("Вхід:", lists)
    print("Результат:", merge_k_lists(lists))

