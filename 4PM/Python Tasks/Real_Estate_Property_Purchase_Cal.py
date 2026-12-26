Customer_name = "mamta"
Property_ID = "PROP101"
Property_area = 5
Price = 400000
Registration_charg_per = 5
Stamp_duty_per = 10
Interior_design_cost = 80000
Discount_per = 5
base_property_price = Property_area * Price
base_property_disc = base_property_price *Discount_per /100
final_property_aft_dis = base_property_price - base_property_disc
registration_charges = final_property_aft_dis * Registration_charg_per/100
Stamp_duty = final_property_aft_dis * Stamp_duty_per /100
Total_cost = final_property_aft_dis + Stamp_duty + registration_charges + Interior_design_cost
Average_cost = Total_cost /Property_area
print(f'''
base property price :{base_property_price}
base property discount :{base_property_disc}
final property after discount :{final_property_aft_dis}
registration charges :{registration_charges}
Stamp duty :{Stamp_duty}
Total cost :{Total_cost}
Average Cost :{Average_cost}''')