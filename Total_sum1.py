# Define a 2D array
arr = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

total_sum = 0  # To store sum of all elements

# Traverse the 2D array
for i in range(len(arr)):          # Loop through rows
    for j in range(len(arr[0])):   # Loop through columns
        total_sum += arr[i][j]

print("Sum of all elements:", total_sum)