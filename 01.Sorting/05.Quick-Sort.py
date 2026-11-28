def partition(arr,low,high):
    pivot = arr[low]
    leftwall = low+1

    for i in range(low+1,high+1):
        if arr[i] < pivot :
            arr[i],arr[leftwall] = arr[leftwall],arr[i]
            leftwall+=1

    pivot_idx = leftwall-1
    arr[pivot_idx],arr[low] = arr[low],arr[pivot_idx]

    return pivot_idx
    

def quick_sort(arr,low,high):
    if low < high :
        part = partition(arr,low,high)
        quick_sort(arr,low,part-1)
        quick_sort(arr,part+1,high)

arr = [2,54,234,78,68,8,1,11,59,97]
print("Before Sorting : " , arr)
quick_sort(arr,0,len(arr)-1)
print("After Sorting : ", arr)
