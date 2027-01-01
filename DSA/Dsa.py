"""#WAP to print numbers 
num = int(input("Enter a number: "))
while num > 0:
    last_digit = num % 10
    print(last_digit)
    num = num // 10"""


"""#WAP to count numbers
num = int(input("Enter a Number: "))
count = 0
while num > 0:
    count += 1
    num = num // 10   
print (count)""" 



"""#WAP for Palindrome 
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
    print("Not a palindrome")"""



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



#WAP to print Factors/Divisors





