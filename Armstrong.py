num = int(input("enter a number"))
temp =num
arr = []
while temp>0:
    digit =temp%10
    arr.append(digit)
    temp//=10
power = len(arr)
result=0
for d in arr:
    result+=d**power
if result == num:
    print(num , "armstrong")
else :
    print("not armstrong")