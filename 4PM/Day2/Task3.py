#Task 3: Product Barcode and Label Generator

Product_name =input("Enter Product name :")
Brand_name = input("Enter Brand NAme :")
Category = input("Enter Category :")
Product_code = input("Enter Product code :")
Country_of_manufacture = input("Enter COuntry Of Manufacture :")

#1.	Remove unnecessary spaces from all inputs.
Name = Product_name.strip(),Brand_name.strip(),Category.strip(),Product_code.strip(),Country_of_manufacture.strip()
print(Name)

#2.	Convert the product name into title case.
Title = Product_name.title()

#3.	Convert the brand name into uppercase.
Upper =Brand_name.upper()

#4.	Convert the category into lowercase.
Lower = Category.lower()

#5.	Create a product label using the product name, brand name, and product code.
Product_label = f"{Brand_name} - {Product_name}{Product_code}"
print(Product_label)

#6.	Print the total number of characters in the product label.
print(len(Product_label))

#7.	Display each character of the product code on a separate line using a for loop.
for i in Product_code:
    print(i)
