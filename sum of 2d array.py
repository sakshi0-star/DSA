arr =[
[1,2,3],
[4,5,6],
[8,9,0]]
total_Sum  = 0
for i in range (len(arr)):
    for j in range(len(arr[0])):
        total_Sum += arr[i][j]

    print("total_sum", total_Sum) 