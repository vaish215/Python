#Task 7: Restaurant Order Summary Generator

Customer_name = input("Enter Customer Name :")
Restaurant_name = input("Enter Restaurant name :")
Food_item = input("Enter Food Item :")
Quantity = eval(input("Enter Quantity :"))
Price_per_item = eval(input("Enter Price Per item :"))

#1.	Convert the customer name into title case.
print(Customer_name.title())

#2.	Convert the restaurant name into uppercase.
print(Restaurant_name.upper())

#3.	Convert the food item into title case.
print(Food_item.title())

#4.	Calculate the total bill using quantity multiplied by price per item.
Total_Bill = Quantity * Price_per_item

#5.	Generate an order description using an f-string.
order_description =f''' 
Customer Name :{Customer_name}
Restaurant NAme :{Restaurant_name}
Food item :{Food_item}
Quantity :{Quantity}
Price per item :{Price_per_item}
'''

#6.	Print the food item character by character using a for loop.
for i in Food_item:
    print(i)

#7.	Display the total number of characters in the order description.
print(len(order_description))
