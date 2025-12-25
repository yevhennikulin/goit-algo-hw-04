import timeit
import random


def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    return merge(left, right)


def merge(left, right):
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


def timsort(arr):
    return sorted(arr)


def compare_algorithms():
    sizes = [100, 500, 1000, 2000, 5000]
    
    print("=" * 80)
    print("ПОРІВНЯННЯ АЛГОРИТМІВ СОРТУВАННЯ")
    print("=" * 80)
    
    for size in sizes:
        print(f"\nРозмір масиву: {size} елементів")
        print("-" * 80)
        
        data = [random.randint(0, 10000) for _ in range(size)]
        
        time_insertion = timeit.timeit(
            lambda: insertion_sort(data.copy()),
            number=10
        ) / 10
        
        time_merge = timeit.timeit(
            lambda: merge_sort(data.copy()),
            number=10
        ) / 10
        
        time_timsort = timeit.timeit(
            lambda: timsort(data.copy()),
            number=10
        ) / 10
        
        print(f"Сортування вставками: {time_insertion:.6f} секунд")
        print(f"Сортування злиттям:   {time_merge:.6f} секунд")
        print(f"Timsort (sorted):     {time_timsort:.6f} секунд")
        
        fastest = min(time_insertion, time_merge, time_timsort)
        print(f"\nПорівняння з найшвидшим алгоритмом:")
        print(f"  - Вставками: {time_insertion/fastest:.2f}x")
        print(f"  - Злиттям:   {time_merge/fastest:.2f}x")
        print(f"  - Timsort:   {time_timsort/fastest:.2f}x")


def merge_k_lists(lists):
    if not lists:
        return []
    
    while len(lists) > 1:
        merged_lists = []
        
        for i in range(0, len(lists), 2):
            if i + 1 < len(lists):
                merged = merge(lists[i], lists[i + 1])
                merged_lists.append(merged)
            else:
                merged_lists.append(lists[i])
        
        lists = merged_lists
    
    return lists[0] if lists else []


def test_merge_k_lists():
    print("\n" + "=" * 80)
    print("ТЕСТУВАННЯ ФУНКЦІЇ merge_k_lists")
    print("=" * 80)
    
    lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
    merged_list = merge_k_lists(lists)
    print("\nПриклад 1:")
    print(f"Вхідні списки: {lists}")
    print(f"Відсортований список: {merged_list}")
    
    lists2 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    merged_list2 = merge_k_lists(lists2)
    print("\nПриклад 2:")
    print(f"Вхідні списки: {lists2}")
    print(f"Відсортований список: {merged_list2}")
    
    lists3 = [[1], [2], [3], [4], [5]]
    merged_list3 = merge_k_lists(lists3)
    print("\nПриклад 3:")
    print(f"Вхідні списки: {lists3}")
    print(f"Відсортований список: {merged_list3}")


def main():
    compare_algorithms()
    test_merge_k_lists()


if __name__ == "__main__":
    main()
