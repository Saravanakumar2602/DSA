def largestElement(nums):
    max_val = float('-inf')

    for i in range(len(nums)):
        if max_val < nums[i]:
            max_val = nums[i]
    return max_val


nums = [3, 3, 6, 1]
print(largestElement(nums))
