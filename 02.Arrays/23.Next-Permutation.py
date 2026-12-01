def nextPermutation(nums: list[int]) -> None:
    ind = -1
    n = len(nums)

    for i in range(n-2,-1,-1):
        if nums[i] < nums[i+1] :
            ind = i
            break

    if ind == -1 : 
        return nums.reverse()

    for i in range(n-1,-1,-1):
        if nums[ind] < nums[i] :
            nums[ind],nums[i] = nums[i],nums[ind]
            break

    
    left, right = ind + 1, n - 1
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1

nums = [1, 2, 3]
nextPermutation(nums)
print(nums)


        
