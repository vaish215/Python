Customer_Name = input("Enter Customer NAme:")
Product_Name = input("Enter Product Name:")
Product_Price = eval(input("Enter Product Price:"))
Quantity = eval(input("Enter Quantity:"))
Discount_Percentage = eval(input("Enter Discount Percentage:"))
GST_Percentage = eval(input("Enter GST Percentage"))

Total_Price = Product_Price * Quantity 
Discount_Amount = (Total_Price*Discount_Percentage)/100
Price_After_Disc = Total_Price - Discount_Amount
GST = (Price_After_Disc * GST_Percentage) /100
Final_Bill = Price_After_Disc + GST
print("\n========== SHOPPING BILL ==========")

print(f'''Customer Name       : {Customer_Name}
Product Name        : {Product_Name}
Product Price       : Rs. {Product_Price:.2f}
Quantity            : {Quantity}
Total Price         : Rs. {Total_Price:.2f}
Discount ({Discount_Percentage}%)   : Rs. {Discount_Amount}
Price After Discount: Rs. {Price_After_Disc:.2f}
GST ({GST_Percentage}%)              : Rs. {GST:.2f}''')

print("-----------------------------------")

print(f"Final Bill Amount   : Rs. {Final_Bill:.2f}")


print("===================================")