def twoSum(nums: list[int], target: int) -> list[int]:

    dic = {}

    for i in range(0,len(nums)):
        rem = target - nums[i]
        if rem in dic :
            return [dic[rem],i]
        dic[nums[i]] = i
    return None

nums = [2, 7, 11, 15]
target = 9
print(twoSum(nums,target))
        
