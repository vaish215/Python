#Task 5: Customer Mobile Number Formatter

Customer_name = input("Enter Customer Name :")
Mobile_number = input("Enter Mobile Number :")
Country_code = input("Enter Country Code:")
City = input("Enter city")
Service_provider_name = input("Enter Service Provider Name :")

#1.	Remove extra spaces from the customer name and service provider name.
Customer = Customer_name.strip()
Serive= Service_provider_name.strip()

#2.	Convert the customer name into title case.
print(Customer_name.title())

#3.	Convert the city into uppercase.
print(City.upper())

#4.	Create a formatted mobile number by combining the country code and mobile number.
print(f"{Country_code} {Mobile_number}")

#5.	Display the last four digits of the mobile number.
print(Mobile_number[-4:])

#6.	Print the mobile number digit by digit using a for loop.
for i in Mobile_number:
    print(i)

#7.	Display a formatted customer contact report using an f-string.
print(f'''
customer Name :{Customer_name}
Mobile Number :{Mobile_number}
Country Code :{Country_code}
City :{City}
Service Provider Name :{Service_provider_name}

''')