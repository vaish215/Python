Customer_Name = input("Enter Customer Name :")
Number_of_Solar_Panels = eval(input("Enter number of solar panels :"))
Cost_of_One_Solar_Panel = eval(input("Enter Cost Of One Solar Panel :"))
Installation_Charges = eval(input("Enter Installation Charges :"))
Daily_Electricity = eval(input("Enter Daily Electricity :"))
Daily_Household  = eval(input("Enter Daily Household :"))
Electricity_Price = eval(input("Enter Electricity Price :"))
Monthly_Electricity_Bill = eval(input("Enter Monthly Electricity Bill :"))
Monthly_Solar_Maintenance = eval(input("Enter Monthly Solar Manintenance :"))


Total_Panel_Cost = Number_of_Solar_Panels * Cost_of_One_Solar_Panel
Total_Installation_Cost = Total_Panel_Cost + Installation_Charges
Daily_Solar_Energy_Generated = Number_of_Solar_Panels * Daily_Electricity 
Monthly_Solar_Energy_Generated = Daily_Solar_Energy_Generated * 30
Monthly_Household_Consumption = Daily_Household  * 30
Monthly_Solar_Energy_Utilized = min(Monthly_Solar_Energy_Generated , Monthly_Household_Consumption)
Monthly_Electricity_Savings = Monthly_Solar_Energy_Utilized * Electricity_Price
Net_Monthly_Savings = Monthly_Electricity_Savings - Monthly_Solar_Maintenance
Annual_Savings = Net_Monthly_Savings * 12
Payback_Period = Total_Installation_Cost / Annual_Savings
Five_Year_Net_Savings = (Net_Monthly_Savings * 60) - Total_Installation_Cost


print("===================Solar Energy Saving Report==================")

print(f'''
Customer Name           :{Customer_Name}
Number of Solar Panels  :{Number_of_Solar_Panels }
Total Panel Cost         :{Total_Panel_Cost}
Installation Charges     :{Installation_Charges}
Total Installation Cost   : {Total_Installation_Cost}
Daily Solar Energy Generated : {Daily_Solar_Energy_Generated}
Monthly Solar Energy Generated :{Monthly_Solar_Energy_Generated}
Monthly Household Consumption : {Monthly_Household_Consumption}
Monthly Electricity Savings : {Monthly_Electricity_Savings}
Monthly Maintenance Cost : {Monthly_Solar_Maintenance }
Net Monthly Savings       :{Net_Monthly_Savings}
Annual Savings             :{Annual_Savings}
Estimated Payback Period in Years:{Payback_Period}
Five-Year Net Savings     :{Five_Year_Net_Savings}

==============================================================================

''')
