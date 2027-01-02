#WAP to print numbers 
num = int(input("Enter a number: "))
while num > 0:
    last_digit = num % 10
    print(last_digit)
    num = num // 10


#WAP to count numbers
num = int(input("Enter a Number: "))
count = 0
while num > 0:
    count += 1
    num = num // 10   
print (count)



#WAP for Palindrome 
num = int (input("Enter a number: "))
result = 0
original = num 
while num > 0:
    ld = num % 10
    result = (result * 10)+ld
    num = num // 10
if result == original:
    print("Number is a palindrome")
else:
    print("Not a palindrome")



#WAP to check Number is Armnstrong or Not
n = int(input("Enter a Number: "))
num = n
total = 0
nod = len(str (n))
while num > 0:
    ld = num % 10
    total = total + (ld**nod)
    num = num // 10
if total == n:
    print("Number is a Armstrong")
else:
    print("Not a Armstrong")



#WAP to check perfect number
# write your code here
number = int(input("Enter Number: "))
total = 0

for i in range(1, number):
    if number % i == 0:
        total += i

if total == number and number > 0:
    print(number, "is a Perfect Number")
else:
    print(number, "is Not a Perfect Number") 



#WAP to check armstrong number
# write your code here
num = int(input("Enter Number: "))

digit = len(str(num))
sum = 0

for i in str(num):
    sum += (int(i) ** digit)

if sum == num :
    print("Armstrong Number")
else:
    print("Not Armstrong Number")




#WAP to check prime number
# write your code here
num = int(input("Enter number: "))
count = 0
for i in range(1,num + 1):
    if num % i == 0:
        count = count + 1
    
if count == 2:
    print(num,"Prime Number")
else:
    print(num,"Not Prime Number")
        





