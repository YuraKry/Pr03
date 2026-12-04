import random

# Допоміжний метод: генерація масиву заданої довжини у діапазоні [min_val, max_val]
def generate_array(length, min_val, max_val):
    return [random.randint(min_val, max_val) for _ in range(length)]

# Допоміжний метод: виведення масиву у форматі "{[cell - 0,value - 4],...}"
def print_array(arr):
    items = ",".join(f"[cell - {i},value - {val}]" for i, val in enumerate(arr))
    print(f"{{{items}}}")

# 1. Bubble Sort (Сортування бульбашкою)
def bubble_sort(arr, ascending=True):
    a = arr.copy()
    n = len(a)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if (ascending and a[j] > a[j + 1]) or (not ascending and a[j] < a[j + 1]):
                a[j], a[j + 1] = a[j + 1], a[j]
    return a

# 2. Insertion Sort (Сортування вставками)
def insertion_sort(arr, ascending=True):
    a = arr.copy()
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and ((ascending and a[j] > key) or (not ascending and a[j] < key)):
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a

# 3. Selection Sort (Сортування вибором)
def selection_sort(arr, ascending=True):
    a = arr.copy()
    n = len(a)
    for i in range(n - 1):
        target_idx = i
        for j in range(i + 1, n):
            if (ascending and a[j] < a[target_idx]) or (not ascending and a[j] > a[target_idx]):
                target_idx = j
        a[i], a[target_idx] = a[target_idx], a[i]
    return a

# Перевірка роботи
data = generate_array(6, 1, 20)
print("Початковий масив:")
print_array(data)

print("\nBubble Sort (True - прямий / False - зворотний):")
print_array(bubble_sort(data, True))
print_array(bubble_sort(data, False))

print("\nInsertion Sort (True - прямий / False - зворотний):")
print_array(insertion_sort(data, True))
print_array(insertion_sort(data, False))

print("\nSelection Sort (True - прямий / False - зворотний):")
print_array(selection_sort(data, True))
print_array(selection_sort(data, False))
