Trip_Destination = input("Enter Destination :")
Total_Distance = eval(input("Enter Total Distance :"))
Vehicle_Mileage  = eval(input("Enter Mileage :"))
Petrol_Price = eval(input("Enter Petrol Price :"))
Number_of_Travelers = eval(input("Enter Number of Travelers :"))
Hotel_Cost = eval(input("Enter Hotel cost :"))
Number_of_Nights = eval(input("Enter Number of Nights :"))
Food_Expense = eval(input("Enter Food Expence :"))
Toll_Charges = eval(input("enter Toll Charges:"))
Other_Expenses = eval(input("Enter other Expence :"))


Fuel_Required = Total_Distance / Vehicle_Mileage
Total_Fuel = Fuel_Required * Petrol_Price
Total_Hotel = Hotel_Cost * Number_of_Nights
Total_Food = Food_Expense  * Number_of_Travelers
Total_Trip = Total_Fuel+ Total_Hotel+ Total_Food + Toll_Charges + Other_Expenses
Cost_Per_Person = Total_Trip  / Number_of_Travelers

print ("=============ROAD TRIP EXPENSE REPORT =============")
print(f'''

Destination          : {Trip_Destination}
Total Distance       : {Total_Distance}
Fuel Required        : {Fuel_Required}
Total Fuel Cost      : Rs.{Total_Fuel:.2f}
Total Hotel Cost     : Rs. {Total_Hotel:.2f}
Total Food Cost      : Rs.{Total_Food:.2f}
Toll Charges         : Rs.{Toll_Charges:.2f}
Other Expenses       : RS.{Other_Expenses:.2f}

''')


print(f'''
----------------------------------------------
Total Trip Cost      :Rs. {Total_Trip:.2f}
Number of Travelers  :{Number_of_Travelers}
Cost Per Person      :Rs. {Cost_Per_Person:.2f}

===============================================
''')