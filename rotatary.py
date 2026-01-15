def rotate90(matrix):
    n = len(matrix)

    # Step 1: Transpose
    for i in range(n):
        for j in range(i, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

    # Step 2: Reverse each row
    for row in matrix:
        row.reverse()

    return matrix
matrix = [[1,2,3],
          [4,5,6],
          [8,9,0]]
print(rotate90(matrix))

