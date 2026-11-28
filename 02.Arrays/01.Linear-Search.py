def Linear_Search(arr,target):
    for i in range(len(arr)) :
        if target == arr[i] :
            return i
    return -1


arr = [2, 54, 234, 78, 68, 8, 1, 11, 59, 97]
print(Linear_Search(arr,11))

