Customer_name = "Nikita"
Car_model = "Mahindra SUV"
Number_of_rental_days = 4
Daily_rental_charge = 200
Total_kilometres_driven = 8
Charge_per_kilometre = 100
total_rental_charges = Number_of_rental_days * Daily_rental_charge
travelling_charges = Total_kilometres_driven * Charge_per_kilometre
subtotal = total_rental_charges + travelling_charges
GST = subtotal *18/100
final_payable_amount = subtotal + GST 
print(f'''
Customer Name :{Customer_name}
Car Model :{Car_model}
Rental Days :{Number_of_rental_days}
Kilometer Driven :{Total_kilometres_driven}
Rental charges :{total_rental_charges}
Travelling Charges :{travelling_charges}
GST :{GST}
Final Amount :{final_payable_amount}
''')