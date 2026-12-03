def findTwoElement(arr):
    
    n = len(arr)
    
    sn = (n*(n+1)) // 2 
    sn2 = (n*(n+1)*(2*n+1)) // 6
    
    s = s2 = 0
    
    for a in arr :
        s += a
        s2 += a * a
        
    
    val1 = s - sn  
    val2 = s2 - sn2
    val2 = val2 // val1
    
    x = (val1 + val2) // 2
    y = x - val1
    
    return [x,y]


arr = [4, 3, 6, 2, 1, 1]
print(findTwoElement(arr))
