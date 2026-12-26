
# Employee Attendance and Salary Calculator


emp_name = input("Enter Employee Name: ")
emp_id = input("Enter Employee ID: ")

monthly_salary = float(input("Enter Monthly Salary: "))
working_days = int(input("Enter Total Working Days: "))
present_days = int(input("Enter Present Days: "))

overtime_hours = float(input("Enter Overtime Hours: "))
overtime_rate = float(input("Enter Overtime Rate Per Hour: "))

salary_per_day = monthly_salary / working_days
present_salary = salary_per_day * present_days
overtime_payment = overtime_hours * overtime_rate
final_salary = present_salary + overtime_payment
salary_deduction = monthly_salary - present_salary
attendance_percentage = (present_days / working_days) * 100


print("\n====== EMPLOYEE SALARY REPORT ======")

print(f"Employee Name          : {emp_name}")
print(f"Employee ID            : {emp_id}")

print("------------------------------------")

print(f'''Monthly Salary         : Rs. {monthly_salary:.2f}
Total Working Days     : {working_days}
Present Days           : {present_days}
Salary Per Day         : Rs. {salary_per_day:.2f}
Salary Based on Present: Rs. {present_salary:.2f}
Salary Deduction       : Rs. {salary_deduction:.2f}''')

print("------------------------------------")

print(f'''Overtime Hours         : {overtime_hours}
Overtime Payment       : Rs. {overtime_payment:.2f}
Attendance Percentage : {attendance_percentage:.2f}%''')

print("------------------------------------")

print(f"Final Salary           : Rs. {final_salary:.2f}")

print("====================================")
