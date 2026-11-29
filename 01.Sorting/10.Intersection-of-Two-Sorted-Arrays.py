def intersection(a, b):
    i = j = 0
    ans = []
    
    while i < len(a) and j < len(b) :
        if a[i] == b[j] :
            if not ans or ans[-1] != a[i] :
                ans.append(a[i])
            i+=1
            j+=1
        elif a[i] > b[j] :
            j+=1
        else :
            i+=1
    return ans

a = [1, 1, 2, 2, 2, 4]
b = [2,2,4,4]
print(intersection(a,b))
