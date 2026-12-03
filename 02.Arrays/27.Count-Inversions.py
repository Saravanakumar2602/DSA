def inversionCount(arr):
    
    def merge(start,mid,end):
        
        left = arr[start : mid+1]
        right = arr[mid+1:end+1]
        
        i = j = 0
        k = start
        
        inv_count = 0
        
        while i < len(left) and j < len(right) :
            if left[i] <= right[j]:
                arr[k] = left[i]
                i += 1
            else :
                arr[k] = right[j]
                inv_count += len(left) - i
                j += 1
            
            k += 1
            
        while i < len(left) :
            arr[k] = left[i]
            i += 1
            k += 1
            
        while j < len(right) :
            arr[k] = right[j]
            j += 1
            k += 1
            
        return inv_count
    


    def mergeSort(start,end):
        
        if start >= end :
            return 0
        
        mid = start + (end-start)//2
        
        inv_count = mergeSort(start,mid)
        inv_count += mergeSort(mid+1,end)
        inv_count += merge(start,mid,end)
        
        return inv_count
        
    return mergeSort(0,len(arr)-1)

arr = [2, 4, 1, 3, 5]
print(inversionCount(arr))
    
