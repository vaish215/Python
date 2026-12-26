Student_name = "sakiii"
Registration_No = 4
Course_name = "Data Analytics and Data Science"
Total_course_fee = 3000
Amount_paid = 1000
Scholership = 5
Scholership_amount = Total_course_fee * Scholership/100
Final_course_fee = Total_course_fee - Scholership_amount
remaining_fee = Final_course_fee - Amount_paid
Payment_completion = Amount_paid/Final_course_fee*100
print(f'''
student Name :{Student_name}
Course Name :{Course_name}
Original Fee :{Total_course_fee}
Scholership Amount :{Scholership_amount}
Final course Fee :{Final_course_fee}
Amount Paid :{Amount_paid}
Remaining Fee :{remaining_fee}
Payment Completion :{Payment_completion}''')
