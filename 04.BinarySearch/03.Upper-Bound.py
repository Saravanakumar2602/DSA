def upperBound(arr, target):
    # code here
    
    n = len(arr)
    
    low = 0
    high = n-1
    
    if arr[high] <= target :
        return n
    
    while low < high :
        
        mid = low + (high - low) // 2
        
        if arr[mid] <= target :
            low = mid + 1
        else :
            high = mid
    
            
    
    return high


arr = [2, 3, 7, 10, 11, 11, 25]
target = 11
print(upperBound(arr,target))
        
