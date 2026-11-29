def missingNumber(nums: list[int]) -> int:
        n = len(nums)
        expectedSum = n*(n+1) // 2
        return expectedSum - sum(nums)

nums = [3,0,1]
print(missingNumber(nums))
