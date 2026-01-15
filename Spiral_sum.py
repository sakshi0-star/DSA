def spiral_sum( matrix):
    n = len(matrix)
    m = len(matrix[0])
    
    left = 0
    right = m-1
    top = 0
    bottom = n-1

    total_sum = 0
    
    while left <= right and top <= bottom:
        total_sum += matrix[top][left]
        if left != right: 
           total_sum += matrix[top][right]
        if top != bottom:
          total_sum += matrix[bottom][right]
        if left != right and top != bottom:
          total_sum += matrix[bottom][left]
        top += 1
        bottom -= 1
        left += 1
        right -= 1
    return total_sum
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

result = spiral_sum(matrix)
print("Sum of spiral corner elements:", result)
    
        