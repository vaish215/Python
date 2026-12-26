
# Electricity Bill Calculator


customer_name = input("Enter Customer Name: ")
customer_id = input("Enter Customer ID: ")

previous_reading = float(input("Enter Previous Meter Reading: "))
current_reading = float(input("Enter Current Meter Reading: "))

rate_per_unit = float(input("Enter Rate per Unit: "))
fixed_charge = float(input("Enter Fixed Charge: "))


units_consumed = current_reading - previous_reading
electricity_charges = units_consumed * rate_per_unit
total_bill = electricity_charges + fixed_charge
average_cost = total_bill / units_consumed

# Display Electricity Bill
print("\n========== ELECTRICITY BILL ==========")

print(f'''Customer Name       : {customer_name}
Customer ID         : {customer_id}''')

print("--------------------------------------")
print(f'''Previous Reading    : {previous_reading}
Current Reading     : {current_reading}
Units Consumed      : {units_consumed}
Rate Per Unit       : Rs. {rate_per_unit:.2f}
Electricity Charges : Rs. {electricity_charges:.2f}
Fixed Charge        : Rs. {fixed_charge:.2f}''')

print("--------------------------------------")

print(f'''Total Bill Amount   : Rs. {total_bill:.2f}
Average Cost/Unit   : Rs. {average_cost:.2f}''')

print("======================================")
