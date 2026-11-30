def leaders(nums):

    ans = [nums[-1]]
    for i in range(len(nums) - 2, -1, -1):
        if ans[-1] < nums[i] :
            ans.append(nums[i])

    ans.reverse()
    return ans

nums = [-3, 4, 5, 1, -30, -10]
print(leaders(nums))
