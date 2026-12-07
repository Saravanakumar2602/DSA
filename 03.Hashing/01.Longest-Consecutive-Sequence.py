def longestConsecutive(nums: list[int]) -> int:

    if not nums :
        return 0

    
    nums = set(nums)
    best = 0

    for num in nums:
        if (num-1) not in nums :
            curr = num
            st = 1

            while curr+1 in nums :
                curr+=1
                st+=1

            best = max(best,st)

    return best

nums = [100, 4, 200, 1, 3, 2]
print(longestConsecutive(nums))
    
