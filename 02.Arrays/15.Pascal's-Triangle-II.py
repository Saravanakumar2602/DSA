def getRow(rowIndex: int) -> list[int]:
    
    ans : [list[list[int]]] = []
    rowIndex += 1

    for row in range(rowIndex):
        
        curr = [1]
        if row > 0:
            prev = ans[-1]
            for col in range(1,row):
                curr.append(prev[col]+prev[col-1])
            
            curr.append(1)

        ans.append(curr)

    return ans[-1]

rowIndex = 3
print(getRow(rowIndex))

