def maxSubArray(nums: list[int]) -> int:
    
    maxSum = currSum = float('-inf')

    for num in nums :

        currSum = max(num,num+currSum)
        maxSum = max(maxSum,currSum)

    return maxSum

nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
print(maxSubArray(nums))
