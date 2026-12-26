#Task 8: Website Username and Password Text Analyzer

Full_name = input("Enter Full Name :")
Desired_username = input("Enter Desired Username :")
Website_name = input("Enter Website Name :")
City_name = input("Enter City Name :")

#1.	Remove unnecessary spaces from the inputs.
print(Full_name.strip())
print(Desired_username.strip())
print(Website_name.strip())
print(City_name.strip())

#2.	Convert the full name into title case.
print(Full_name.title())

#3.	Convert the username into lowercase.
print(Desired_username.lower())

#4.	Convert the website name into uppercase.
print(Website_name.upper())

#5.	Count the number of characters in the username.
print(len(Desired_username))

#6.	Display the username in reverse order using string slicing.
print(Desired_username[::-1])

#7.	Print each character of the username using a for loop.
for i in Desired_username:
    print(i)
