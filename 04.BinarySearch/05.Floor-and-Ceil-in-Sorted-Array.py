def find_floor_and_ceil(arr, x):
    n = len(arr)
    low, high = 0, n - 1
    floor_idx = -1
    ceil_idx = -1

    while low <= high:
        mid = low + (high - low) // 2

        if arr[mid] == x:
            floor_idx = mid
            ceil_idx = mid
            break
        elif arr[mid] < x:
            floor_idx = mid
            low = mid + 1
        else:  # arr[mid] > x
            ceil_idx = mid
            high = mid - 1

    floor_val = arr[floor_idx] if floor_idx != -1 else None
    ceil_val = arr[ceil_idx] if ceil_idx != -1 else None

    print(f"Array: {arr}, x: {x}")
    print(f"Floor -> index: {floor_idx}, value: {floor_val}")
    print(f"Ceil  -> index: {ceil_idx}, value: {ceil_val}")
    return floor_idx, ceil_idx


# Example usage
arr = [1, 2, 8, 10, 10, 12, 19]
find_floor_and_ceil(arr, 5)
