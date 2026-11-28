def recursive_insertion_sort(arr: list, n: int) -> None:
    if n <= 1:
        return

    recursive_insertion_sort(arr,n-1)

    last = arr[n-1]
    j = n-2

    while j >= 0 and arr[j] > last :
        arr[j+1] = arr[j]
        j-=1

    arr[j+1] = last


arr = [2, 54, 234, 78, 68, 8, 1, 11, 59, 97]
print("Before Sorting :", arr)
recursive_insertion_sort(arr, len(arr))
print("After Sorting  :", arr)
