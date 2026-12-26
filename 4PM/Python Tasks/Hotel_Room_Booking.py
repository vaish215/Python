Customer_name = "Pranav pandit"
hotel_name = "Raj Hotel"
number_of_rooms = 2
Price_per_room = 1200
Number_of_night = 2
Discount_per = 10 
room_charge = number_of_rooms * Price_per_room * Number_of_night
Discount_amount = room_charge * Discount_per/100
amount = room_charge - Discount_amount
service_charge = amount * 5/100
final_bill = amount + service_charge
print(f'''
Customer Name :{Customer_name}
Hotel Name : {hotel_name}
Number of Rooms : {number_of_rooms}
number of Nights : {Number_of_night}
Discount : {Discount_amount}
Service Charge : {service_charge}
Final Bill : {final_bill}''')
