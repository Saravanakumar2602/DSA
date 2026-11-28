def merge(arr,l,m,r):
    
    left = arr[l : m + 1]
    right = arr[m + 1 : r + 1]
    
    i = j = 0
    k = l
    
    while i < len(left) and j < len(right):
        
        if left[i] <= right[j] :
            arr[k] = left[i]
            i+=1
        else :
            arr[k] = right[j]
            j+=1
        
        k+=1
            
    while i < len(left) :
        arr[k] = left[i]
        i+=1
        k+=1
    while j < len(right) :
        arr[k] = right[j]
        j+=1
        k+=1
    

def mergeSort(arr,start : int,end : int):
    
    if start >= end:
        return 
        
    
    mid = start + (end - start)//2
    
    left = mergeSort(arr,start,mid)
    right = mergeSort(arr,mid+1,end)
    merge(arr,start,mid,end)
    


arr = [2,5,2,7,0,34,64,75,79]
print("Before Sorting : " , arr)
mergeSort(arr,0,len(arr)-1)
print("After Sorting : ",arr)
