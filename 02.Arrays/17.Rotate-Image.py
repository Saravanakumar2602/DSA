def rotate( matrix: list[list[int]]) -> None:


    row_size = len(matrix)
    col_size = len(matrix[0])

    ans = [[0] * row_size for _ in range(col_size)]

    for row in range(0,row_size):
        for col in range(0,col_size) :
            ans[row][col] = matrix[col][row]

    for row in range(0,row_size):
        matrix[row] = ans[row][::-1]


matrix = [[1,2,3],[4,5,6],[7,8,9]]
print(matrix)
rotate(matrix)
print(matrix)

        
