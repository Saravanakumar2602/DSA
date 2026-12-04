def maxProduct(nums: list[int]) -> int:
        
        res = nums[0]

        currMax = nums[0]
        currMin = nums[0]

        for i in range(1,len(nums)):

            if nums[i] < 0 :
                currMax,currMin = currMin,currMax

            currMax = max(currMax*nums[i],nums[i])
            currMin = min(currMin*nums[i],nums[i])

            res = max(currMax,res)

        return res

nums = [2, 3, -2, 4]
print(maxProduct(nums))
