## **Question 1: EV Charging Station Calculator**

'''**Problem Statement:**

Write a Python program to calculate the charging cost of an electric vehicle based on the battery capacity, 
current battery percentage, and charging station type.

Requirements:

1. Take battery capacity in kWh, current battery percentage, and charging station type (`Normal`, `Fast`, or `Ultra`) as input.
2. Calculate the energy required to charge the battery to 100%.
3. Charging rates per kWh:
   - Normal: â‚¹8
   - Fast: â‚¹12
   - Ultra: â‚¹16
4. If the required energy is more than 40 kWh, apply an additional service charge of â‚¹150.
5. If the battery is already at 100%, display `"Battery is already fully charged."`
6. Display the energy required, charging cost, service charge, and final amount.'''



capacity = float(input("Enetr battery capacity (in kwh): "))
current_percent = float(input("Eneter current battery percentage (0-100): "))
station_type = input("Enetr current station type (Normal/Fast/Ultra): ").strip().capitalize()

if current_percent == 100:
    print("Battery is already fully charged.")
elif capacity <= 0 or current_percent <0 or current_percent >100:
    print("Invalid battery details.")
else:
    if station_type == "Normal":
        rate = 8
    elif station_type == "Fast":
        rate = 12
    elif station_type == "Ultra":
        rate = 16
    else:
        rate = None
        print("Invalid charging station type.")

    if rate is not None:
        energy_required = capacity * ((100 - current_percent) / 100)
        charging_cost = energy_required * rate
        service_charge = 150 if energy_required >40 else 0
        final_amount = charging_cost + service_charge

        print("\n--- EV Charging Summary ---")
        print(f"Energy Required : {energy_required:.2f} kWh")
        print(f"Charging Cost   : ₹{charging_cost:.2f}")
        print(f"Service Charge  : ₹{service_charge:.2f}")
        print(f"Final Amount    : ₹{final_amount:.2f}")

        


## **Question 2: Water Tank Supply Management**

'''**Problem Statement:**

Write a Python program to calculate the water supply cost for a building based on tank capacity, current water level, and water supply type.

Requirements:

1. Take tank capacity in litres, current water level in litres, and supply type (`Regular` or `Emergency`) as input.
2. Calculate the quantity of water required to fill the tank.
3. Water supply rates:
   - Regular: â‚¹0.50 per litre
   - Emergency: â‚¹1.20 per litre
4. If the required water is more than 5,000 litres, apply a 10% discount on the water cost.
5. If the tank is already full, display `"No water required."`
6. If the current water level exceeds the tank capacity, display `"Invalid water level."`
7. Display the required water quantity, original cost, discount, and final cost.'''

capacity = float(input("Enter tank capacity (in liters):"))
current_level = float(input("Enter current water level (in litres): "))
supply_type = input("Enter supply type (Regular/Emergency): ").strip().capitalize()

if current_level > capacity:
    print("Invalid water level.")
elif current_level == capacity:
    print("No water required.")
elif capacity <= 0 or current_level < 0:
    print("Invalid tank details.")
else:
    if supply_type == "Regular":
        rate = 0.50
    elif supply_type == "Emergency":
        rate= 1.20
    else:
        rate = None
        print("Inavalid supply type.")

    if rate is not None:
        required_water = capacity - current_level
        original_cost = required_water * rate
        dicount = original_cost * 0.10 if required_water > 5000 else 0
        final_cost = original_cost - dicount

        print(f'''
------water supply summary------
Required water :{required_water:.2f} liters
Original cost :rs.{original_cost:.2f}
Discount :rs.{dicount:.2f}
Final cost :rs.{final_cost:.2f}
''')





## **Question 3: Mobile Data Plan Calculator**

'''**Problem Statement:**

Write a Python program to calculate the monthly internet charges based on data consumption and the selected network plan.

Requirements:

1. Take the monthly data usage in GB and plan type (`Basic`, `Standard`, or `Premium`) as input.
2. Apply the following plan rules:

| Plan     | Included Data | Monthly Charge |
| -------- | ------------- | -------------- |
| Basic    | 20 GB         | â‚¹199           |
| Standard | 50 GB         | â‚¹399           |
| Premium  | 100 GB        | â‚¹699           |

3. If usage exceeds the included data limit, charge â‚¹10 for every additional GB.
4. If usage exceeds the plan limit by more than 20 GB, apply an additional penalty of â‚¹100.
5. If data usage is negative, display `"Invalid data usage."`
6. Display the plan charge, extra data charges, penalty, and total payable amount.

Assume data usage can be entered in whole numbers only.'''

usage = int(input("Enter monthly data usage (in GB): "))
plan_type = input("Enter plan type (Basic/Standard/Premium): ").strip().capitalize()

if usage < 0:
    print("Invalid data usage.")
else:
    if plan_type == "Basic":
        included_data = 20
        plan_charge = 199
    elif plan_type == 'Standard':
        included_data = 50
        plan_charge = 399
    elif plan_type == "Premium":
        included_data = 100
        plan_charge = 699
    else:
        included_data = None
        print("Invalid plan type.")

    if included_data is not None:
        extra_data = max(0, usage - included_data)
        extra_data_charge = extra_data * 10
        penalty = 100 if extra_data > 20 else 0
        total_payable = plan_charge + extra_data_charge +penalty

        print(f'''
\n------ Mobile Data Bill Summary ------
Plan Charge :rs.{plan_charge:.2f}
Extra Data Charges :rs.{extra_data_charge:.2f}
Penalty :rs.{penalty:.2f}
Total Payable :rs.{total_payable:.2f}
''')



## **Question 4: 3D Printing Cost Estimator**

'''**Problem Statement:**

A 3D printing shop charges customers according to the material required and printing duration. Write a Python program to calculate the total printing cost.

Requirements:

1. Take material weight in grams, printing time in hours, and material type (`PLA`, `ABS`, or `Resin`) as input.
2. Material rates per gram:
   - PLA: â‚¹2
   - ABS: â‚¹3
   - Resin: â‚¹5
3. Machine usage charge is â‚¹30 per printing hour.
4. If material weight exceeds 500 grams, apply a 12% discount on the material cost.
5. If printing time exceeds 10 hours, add a machine maintenance fee of â‚¹200.
6. If material weight or printing time is zero or negative, display `"Invalid printing details."`
7. Display the material cost, discount, machine charge, maintenance fee, and final cost.
'''
weight = float(input("Enter material weight (in grams): "))
print_time = float(input("Enter printing time (in hours): "))
material = input("Enter material type (PLA/ABS/Resin): ").strip().upper()

if weight <= 0 or print_time <= 0:
    print("Invalid printing details.")
else:
    if material == "PLA":
        rate = 2
    elif material == "ABS":
        rate = 3
    elif material == "RESIN":
        rate = 5
    else:
        rate =None
        print("Invalid material type.")

    if rate is not None:
        material_cost = weight * rate
        discount = material_cost * 0.12 if weight > 500 else 0
        machine_charge =print_time *30
        maintenance_fee = 200 if print_time >10 else 0
        final_cost = (material_cost - discount) + machine_charge + maintenance_fee

        print(f'''
\n ---- 3D Printing Cost Summary -----
Material Cost :rs.{material_cost:.2f}
Discount  :rs.{discount:.2f}
MAchine Charge :rs{machine_charge:.2f}
Maintenance Fee :rs.{maintenance_fee:.2f}
Final Cost :rs.{final_cost:.2f}

''')




## **Question 5: Cloud Storage Cost Calculator**

'''**Problem Statement:**

Write a Python program to calculate the monthly cloud storage cost based on storage usage and subscription type.

Requirements:

1. Take storage usage in GB and subscription type (`Personal`, `Professional`, or `Business`) as input.
2. Apply the following subscription rules:

| Subscription | Included Storage | Monthly Charge |
| ------------ | ---------------- | -------------- |
| Personal     | 50 GB            | â‚¹99            |
| Professional | 200 GB           | â‚¹299           |
| Business     | 1,000 GB         | â‚¹999           |

3. If storage usage exceeds the included limit, charge â‚¹3 per additional GB.
4. If total storage usage exceeds 500 GB, add a one-time backup fee of â‚¹250 for that month.
5. If storage usage is negative, display `"Invalid storage usage."`
6. Display the subscription charge, extra storage charge, backup fee, and final monthly amount.'''

usage = float(input("Enter storage usage (in GB): "))
subscription = input("Enter subscription type (Personal/Professional/Business): ").strip().capitalize()

if usage < 0:
    print("Invalid storage usage.")
else:
    if subscription == "Personal":
        included_storage = 50
        sub_charge = 99
    elif subscription == "Professional":
        included_storage = 200
        sub_charge = 299
    elif subscription == "Business":
        included_storage = 1000
        sub_charge = 999
    else:
        included_storage = None
        print("Invalid subscription type.")

    if included_storage is not None:
        extra_storage = max(0, usage - included_storage)
        extra_storage_charge = extra_storage * 3
        backup_fee = 250 if usage > 500 else 0
        final_amount = sub_charge + extra_storage_charge + backup_fee

        print(f'''
\n----- Cloud Storage Bill Summary ------
Subscription Charge :rs.{sub_charge:.2f}
Extra Storage Charge :rs.{extra_storage_charge:.2f}
Backup Fee :rs.{backup_fee:.2f}
Final Monthly Amount :rs.{final_amount:.2f}
''')



        

        