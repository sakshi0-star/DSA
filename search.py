arr  =[[1,2,3],
       [4,5,6],
       [8,9,0]]
target = 5
found = any(target in row for row in arr)
print("exists? ", found)
