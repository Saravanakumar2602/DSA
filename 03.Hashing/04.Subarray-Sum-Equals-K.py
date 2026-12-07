def subarraySum(nums: List[int], k: int) -> int:
    
    count = 0
    preSum = 0
    dic = {}

    for i in range(len(nums)):

        preSum += nums[i]

        if preSum == k :
            count += 1

        rem = preSum - k

        if rem in dic:
            count += dic[rem]

        
        dic[preSum] = dic.get(preSum,0)+1

    return count

nums = [1, 1, 1]
k = 2
print(subarraySum(nums,k))
