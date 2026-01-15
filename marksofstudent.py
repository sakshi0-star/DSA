n = int (input("enter number of students"))
marks =[]

print("enter marks")

for i in range (n) :
    m = int(input())
    marks.append(m)
print(marks)

total_marks = 0
avg_marks = 0
Highest_marks = marks[0]
lowest_marks = marks[0]
pass_count = 0
fail_count = 0

for m in marks:
    total_marks=total_marks+m
    avg_marks = total_marks/n
    if m> Highest_marks:
        Highest_marks=m
    if m< lowest_marks:
        lowest_marks=m
    if m >=40:
        pass_count = pass_count+1
    else :
        fail_count=fail_count+1
print("Total_marks = ", total_marks )   
print("avg_marks =" , avg_marks )
print("Highest_marks=" , Highest_marks) 
print("lowest_marks =", lowest_marks)
print("pass_count = " , pass_count)
print("fail_count="  ,fail_count)


    