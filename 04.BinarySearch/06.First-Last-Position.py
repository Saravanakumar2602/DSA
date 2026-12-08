def searchRange(nums: list[int], target: int) -> list[int]:

    left = binarySearch(nums,target,True)
    right = binarySearch(nums,target,False)

    return [left,right]
        
def binarySearch(nums,target,leftBias):

    low = 0
    high = len(nums) - 1
    ans = -1

    while low <= high :

        mid = low + (high-low) // 2

        if nums[mid] > target :
            high = mid - 1
        elif nums[mid] < target :
            low = mid + 1
        else :
            ans = mid

            if leftBias :
                high = mid - 1
            else :
                low = mid + 1

    return ans


nums = [5, 7, 7, 8, 8, 10]
target = 8
print(searchRange(nums,target))
