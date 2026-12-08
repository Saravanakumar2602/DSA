def searchInsert(nums: list[int], target: int) -> int:
    
    n = len(nums)

    low = 0
    high = n-1

    if nums[high] < target :
        return n

    
    while low < high :

        mid = low + (high - low) // 2

        if nums[mid] < target :
            low = mid + 1
        else :
            high = mid

    return low

nums = [1, 3, 5, 6]
target = 5
print(searchInsert(nums,target))
