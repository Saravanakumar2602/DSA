def largestElement(nums):
    max_val = float('-inf')
    second_max_val = float('-inf')

    for i in range(len(nums)):
        if max_val < nums[i]:
            second_max_val = max_val
            max_val = nums[i]
        elif second_max_val < nums[i] < max_val :
            second_max_val = nums[i]
            
    return second_max_val if second_max_val != float('-inf') else None


nums = [3,0,5,6,7,9,3, 6, 1]
print(largestElement(nums))
