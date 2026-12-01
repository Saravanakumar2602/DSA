 n = len(nums)
    nums.sort()
    ans = []

    for i in range(0,n-3):
        if nums[i] > target :
            break;

        if i > 0 and nums[i] == nums[i-1] :
            continue 

        for j in range(i+1,n-2):

            if j > i+1 and nums[j] == nums[j-1] :
                continue 

            l,r = j+1,n-1

            while l < r :

                tot = nums[i]+nums[j]+nums[l]+nums[r]

                if tot == target :
                    ans.append([nums[i],nums[j],nums[l],nums[r]])

                    while l < r and nums[l] == nums[l+1] :
                        l+=1

                    while l < r and nums[r] == nums[r-1] :
                        r-=1

                    l+=1
                    r-=1

                elif  tot>target:
                    r-=1
                else :
                    l+=1
                    
    return ans
