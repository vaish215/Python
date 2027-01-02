#WAP to check number is perfect or not
"""number = int(input("Enter number :"))
total = 0

for num in range(1,number):
    if number % num == 0:
        total += num
if total == number :
    print("number is perfect")
else:
    print("number is not perfect")"""


#WAP to check number is prime or not
#1.
"""number = int(input("Enter number :"))
count = 0
for i in range(1,number+1):
    if number % i == 0:
        count += 1

if count == 2:
    print(f"{number} is prime")
else:
    print(f"{number} is not prime")


#2.
number = int(input("Enter number :"))
for num in range(2,number):
    if number % num ==0:
        print("Not Prime")
        break
else:
    print("Prime")"""


#can we use else with for loop ??
#Ans:   The else block runs only if the loop finishes all its iterations naturally without hitting break statement.

"""for i in range(1,5):
    if i == 8:
        break
    print(i)
else:
    print("Hello")"""


#WAP to iterate all prime number from given List
# write your code here
"""numbers = [7, 12, 13, 20, 17, 25, 29, 36, 41, 49, 53, 60]
for num in numbers:
    for n in range(2,num):
        if num % n == 0:
            break
    else:
        print(num)"""


#Write a Python program to create a list of integers and 
# iterate through the list to find and display all perfect numbers.
# write your code here
"""numbers = [6, 12, 28, 15, 496, 20, 8, 335, 45, 8128, 36, 55]

for n in numbers:
    total = 0
    for i in range(1,n):
        if n % i == 0:
            total += i
    if total == n:
        print(n)"""




#WAP to print Total Count and Sum of prime number from given List
# write your code here
"""numbers = [7, 12, 13, 20, 17, 25, 29, 36, 41, 49, 53, 60]

count = 0
total = 0

for num in numbers:
    for i in range(2,num):
        if num % i == 0:
            break
    else:
        count += 1
        total += num

print("count :",count)
print("Total :",total)"""


#WAP to iterate and display all Armstrong Numbers
numbers = [153,12,370,25,371,45,407,1634,89,8208,10,9474]

for num in numbers :
    digit = len(str(num))
    sum = 0
    for i in str(num):
        sum += (int(i) ** digit)

    if sum == num:
        print(num)



#Write a Python program to iterate through a list of integers and
#  count the total COUNT and Total Sum of Armstrong number
numbers = [6, 7, 12, 13, 28, 17, 20, 29, 496, 41, 45, 53, 8128, 60]

count = 0
total_sum = 0

for num in numbers:
    digit = len(str(num))
    sum = 0
    for i in str(num):
        sum += int(i) ** digit
    if sum == num :
        count += 1
        total_sum += num

print("Total Count :",count)
print("Total Sum :",total_sum)



#WAP to check given word is Palindrome or Not
name = input("Enter Name :")
rev = ""
for ch in name:
    rev = ch +rev
if rev == name:
    print("Palindrome")
else:
    print("Not Palindrome")



#WAP to iterate All Palindrome word from give list
# write your code here
words = ["madam", "hello", "level", "python", "radar", "world", "civic", "apple", "refer", "rotor"]
for i in words:
    rev = ""
    for ch in i:
        rev = ch + rev
    if i == rev:
        print(i)




