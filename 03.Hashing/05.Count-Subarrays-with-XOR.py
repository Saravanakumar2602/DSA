def subarrayXor(arr, m):
    # code here
    
    dic = {}
    count = 0
    preXor = 0
    
    for a in arr :
        
        preXor ^= a
        
        if preXor == m :
            count += 1
            
        rem = preXor ^ m
        
        if rem in dic :
            count += dic[rem]
            
        
        dic[preXor] = dic.get(preXor,0) +  1
        
    return count

arr = [4, 2, 2, 6, 4]
k = 6

print(subarrayXor(arr,k))
