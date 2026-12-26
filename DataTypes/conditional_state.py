'''
flow control statements:

    1.conditional statement
    2.iterative statement
    3.transfer statement


'''

#1.Conditonal statements

# print("start..")
# num = int(input("Enter number :"))
# if num > 0:
#     print(num,"is a positive number")
# print("stop")



# print("start..")
# num = int(input("Enter number :"))
# if num % 5 == 0:
#     print(num,"is a divisible by 5")
# # print("stop")



# name = input("Enter name :")
# age = int(input("Enter age :"))
# if age >= 18 :
#     print(name,"you are eligible for voting")



# numbers = [ 10,-20,30,40,-50,60,70,-80,90,100]
# #WAP to iterate all negative numbers from list
# for i in numbers:
#     if i < 0:
#         print(i)



# numbers = [ 10,-20,30,40,-50,60,70,-80,90,100]
# #WAP to print all positive numbers
# for i in numbers:
#     if i > 0:
#         print(i)




# numbers = [1,2,3,4,5,6,7,8,9,10]
# #WAP to print all even numbers from list
# for i in numbers:
#     if i % 2 == 0:
#         print(i)



# numbers = [1,2,3,4,5,6,7,8,9,10]
# #WAP to print all odd numbers from list
# for i in numbers:
#     if i % 2 != 0:
#         print(i)



# numbers = [ 10,-20,30,40,-50,60,70,-80,90,100]
# #WAP to print list of all positive numbers from given list
# new_list = []
# for i in numbers:
#     if i > 0:
#         new_list.append(i)
# print(new_list)



students = ["pranav","varun","arun","vijay","sujay","sumit","vaishali","vaibhav","ajay"]
#WAP to print name starts with v
# for i in students:
#     if i.startswith("v"):
#         print(i)



# for name in students:
#     if name[0] == "v" :
#         print(name)



#WAP to print list reverse
"""students = ["pranav","varun","arun","vijay","sujay","sumit","vaishali","vaibhav","ajay"]
new_stu =[]
for name in students:
    new_stu.append(name[::-1])
print(new_stu)
"""


#conditional statement :-
#2.if - else
'''
syntax:

if cond:
    code 1
else:
    code 2

'''

# num= int(input("Enter a number :"))
# if num >= 50:
#     print(f'{num} is GT or equal to 50')
# else:
#     print(f'{num} is LT 50')


# num = int(input("Enter a number :"))
# if num % 10 == 0:
#     print(f'{num} is divisible by 10')
# else:
#     print(f'{num} is not divisible by 10')


#WAP to check num is positive or negative
"""num = int(input("Enter a number :"))
if num > 0:
    print(f'{num} is positive')
else:
    print(f'{num} is negative')"""


#WAP to check num is even or odd
"""num = int(input("Enter a number :"))
if num % 2 == 0:
    print(f'{num} is EVEN')
else:
    print(f'{num} is ODD')"""

#user ---> username and password ---->login   ---->invalid username or password
# org_user = "vaish"
# org_pass ="1234"
# username = input("Enter username :")
# password = input("Enter password :")
# if username == org_user and password == org_pass:
#     print("login successful")
# else:
#     print("Invalid username or password")


"""ATM = int(input("Enter PIN :"))
Pin = 1523
if ATM == Pin :
    print("Access Granted")
else:
    print("Inavlid PIN")


Purchase_amount = eval(input("Enter total purchase amount :"))
if Purchase_amount >= 5000:
    print(f"You are eligible for a 20% discount")
else:
    print("You are not eligible for a discount")"""




"""emp_sal = [10000,20000,30000,40000,50000,60000,70000,80000]
#WAP to print
Low_sal = []
high_sal =[]
for sal in emp_sal:
    if sal >= 50000:
        high_sal.append(sal)
    else:
        Low_sal.append(sal)
print(f'Low salary :{Low_sal}')
print(f'high salary :{high_sal}')"""


"""marks = [35,80,22,67,90,28,45,76,25,55]
pass_list = []
fail_list =[]
for mar in marks:
    if mar >= 35:
        pass_list.append(mar)
    else:
        fail_list.append(mar)
print(f'pass list :{pass_list}')
print(f'fail list :{fail_list}')"""




password = ["vaibhav","vaibhav@1234","vaibhav123","abc123","Pyhton2025","Data@1234","12345678","HelloWorld","Admin123","Test#2026","KiranAcademy123","python@","987654321","DataScience99","Abc12345"]
correct_format = []
wrong_format = []

for name in password:
    letter = False  
    number = False

    for ch in name:
        if ch.isalpha():
            letter = True
        if ch.isdigit():
            number = True

    if len(name) > 7 and letter and number and name.isalnum():
        correct_format.append(name)
    else:
        wrong_format.append(name)

print(f"Correct format : {correct_format}")
print(f"Wrong format : {wrong_format}")
        



#if - elif - else
"""num = int(input("Enetr num:"))
if num>0:
    print(f'{num} is positive')
elif num<0:
    print(f'{num} is negative')
else:
    print(f'{num} is zero')
"""


#grade system
"""print("The kiran academy")
marks = float(input("enter marks:"))
if marks >=90:
    print("A+")
elif marks >=80:
    print("A")
elif marks >=70:
    print("B+")
elif marks >=60:
    print("B")
else:
    print("C")
print("THANK YOU !!!!")"""


#Shopping Bill Discount calculator
bill_amount = float(input("Enter Your bill amount: "))
if bill_amount >= 10000:
    discount_per = 20
    discount = bill_amount * discount_per / 100
elif bill_amount >= 5000:
    discount_per = 10
    discount = bill_amount * discount_per / 100   
elif bill_amount >= 2000:
    discount_per = 5
    discount = bill_amount * discount_per /100
else:
    discount_per = 0
    discount = 0

final_amt = bill_amount - discount

print(f"original bill amount :{bill_amount}")
print(f'discount percentage :{discount_per}%')
print(f'discount amt :{discount}')
print(f'Final bill amount :{final_amt}')



#movie ticket eligibility
"""age =int(input("Enter age: "))
if age < 5:
    print("Free entry")
elif age < 18:
    print("Child ticket")
else:
    print("Adult ticket")"""

#student grade category
marks = int(input("Enter marks :"))
if marks >= 75:
    print("Distinction")
elif marks >= 60:
    print("First class")
elif marks >= 35:
    print("Pass")
else:
    print("Fail")






