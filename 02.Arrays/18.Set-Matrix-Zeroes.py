def setZeroes(matrix: list[list[int]]) -> None:

    row_size = len(matrix)
    col_size = len(matrix[0])

    row = [1]*row_size
    col = [1]*col_size

    for i in range(row_size):
        for j in range(col_size):
            if matrix[i][j] == 0 :
                row[i] = 0
                col[j] = 0

    for i in range(row_size):
        for j in range(col_size):
            if row[i] == 0 or col[j] == 0 :
                matrix[i][j] = 0

matrix = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
setZeroes(matrix)
print(matrix)

        


        
