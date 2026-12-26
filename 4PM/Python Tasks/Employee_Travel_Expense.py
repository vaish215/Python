Employee_name = "garry"
Employee_ID = 112
Number_of_travel_days = 4
Daily_food_allowance = 200
Hotel_charge_per_night = 300
Total_travelling_ticket_cost = 4000
Local_transportation_expenses = 1000
total_food_allowance = Daily_food_allowance * Number_of_travel_days
total_hotel_expenses = Hotel_charge_per_night * Number_of_travel_days
total_travel_expenses = total_food_allowance + total_hotel_expenses + Total_travelling_ticket_cost + Local_transportation_expenses
reimbursement = total_travel_expenses + (total_travel_expenses * 0.10)
average_expense = total_travel_expenses / Number_of_travel_days
print(f'''
Employee name :{Employee_ID}
Employee ID :{Employee_ID}
Number of travel days :{Number_of_travel_days}
Daily food allowance :{Daily_food_allowance}
Hotel charge per night :{Hotel_charge_per_night}
Total travelling ticket cost :{Total_travelling_ticket_cost}
Local transportation expenses :{Local_transportation_expenses}
total food allowance :{total_food_allowance}
total hotel expenses :{total_hotel_expenses}
total travel expenses :{total_travel_expenses}
reimbursement :{reimbursement}
average expense :{average_expense}''')