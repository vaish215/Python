Customer_Name = "Prachi"
Product_Name = "Mobile"
Price = 10000
Quantity_Purchased = 2
Discount_Percentage = 5
Total_Price = Price* Quantity_Purchased
Discount = Total_Price * Discount_Percentage/100
Amount_After_Discount = Total_Price - Discount
Gst = Amount_After_Discount * 18/100
Final_Bill = Amount_After_Discount + Gst
print(f'''
Customer Name :{Customer_Name}
Product Name :{Product_Name}
Quantity Purchased :{Quantity_Purchased}
Discount :{Discount_Percentage}
Gst: {Gst}
Final Bill:{Final_Bill}
''')
