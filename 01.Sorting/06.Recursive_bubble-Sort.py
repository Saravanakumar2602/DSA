def recursive_bubble_sort(arr: list, n: int) -> None:
    if n <= 1:
        return

    swapped = False
    for i in range(n - 1):
        if arr[i] > arr[i + 1]:
            arr[i], arr[i + 1] = arr[i + 1], arr[i]
            swapped = True

    if not swapped:
        return

    recursive_bubble_sort(arr, n - 1)


arr = [2, 54, 234, 78, 68, 8, 1, 11, 59, 97]
print("Before Sorting :", arr)
recursive_bubble_sort(arr, len(arr))
print("After Sorting  :", arr)
