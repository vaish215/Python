#Task 1: Customer Feedback Analyzer

Customer_name = input("Enter Customer Name :")
Shopping_mall_name = input("Enter Shopping Mall Name :")
Feedback_message = input("Enter Feedback Message :")
Product_purchased = input("Enter Product Purchased :")
City_name = input("Enter City Name :")

#1.Remove unnecessary spaces from the beginning and end of each input.
print(Customer_name.strip())
print(Shopping_mall_name.strip())
print(Feedback_message.strip())
print(Product_purchased.strip())
print(City_name.strip())

#2.	Convert the customer name and city name into title case.
name =Customer_name.title()
namet =City_name.title()

#3.	Convert the shopping mall name into uppercase.
Upper = Shopping_mall_name.upper()

#4.	Convert the feedback message into lowercase.
Lower = Feedback_message.lower()

#5.	Display the cleaned information in a well-formatted report using an f-string.
print(f'''
Customer Name : {name}
City Name :{namet}
Shopping Mall NAme :{Upper}
Feedback Message :{Lower}
''')


#6.	Print each character of the feedback message on a separate line using a for loop.
for i in Feedback_message:
    print(i)
