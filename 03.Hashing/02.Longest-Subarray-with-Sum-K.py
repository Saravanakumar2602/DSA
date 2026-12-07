def longestSubarray(arr, k):  
    dic = {}
    maxLen = 0
    preSum = 0
    
    for i in range(0,len(arr)):
        
        preSum += arr[i]
        if(preSum == k):
            maxLen = max(maxLen,i+1)
            
        rem = preSum - k
        if rem in dic :
            length = i - dic[rem]
            maxLen = max(maxLen,length)
            
        
        if preSum not in dic :
            dic[preSum] = i
            
    return maxLen

arr = [10, 5, 2, 7, 1, -10]
k = 15
print(longestSubarray(arr,k))
