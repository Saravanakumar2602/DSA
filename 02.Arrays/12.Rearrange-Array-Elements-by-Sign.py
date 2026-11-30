def rearrangeArray(nums: list[int]) -> list[int]:  
    ans = [0]*len(nums)
    
    pos = 0
    neg = 1

    for num in nums :
        if num > 0 :
            ans[pos] = num
            pos+=2
        else :
            ans[neg] = num
            neg+=2

    return ans

nums = [3,1,-2,-5,2,-4]
print(rearrangeArray(nums))
