def lowerBound(arr, target):
    # code here
    
    low = 0
    high = len(arr) 
    
    while low < high :
        
        mid = low + (high - low) // 2
        
        if arr[mid] < target :
            low = mid + 1
        else :
            high = mid
            
    return low

arr = [2, 3, 7, 10, 11, 11, 25]
target = 9
print(lowerBound(arr,target))
