num =input("Enter number :")
res = 0
ori = int(num)
ldc = int(num)
for i in num:
    ld = ldc % 10
    res = (res*10)  +ld
    ldc = ldc // 10
if (res == ori):
    print("is a palindrome")
else:
    print("not palindrome")




