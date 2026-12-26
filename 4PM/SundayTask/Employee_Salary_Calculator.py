Employee_ID = eval(input("Enter Empolyee ID:"))
Employee_Name = input("Enter Employee Name:")
Basic_Salary = eval(input("Enter Basic Salary:"))
HRA_Percentage =eval(input("Enter HRA Percentage:"))
DA_Percentage = eval(input("Enter DA Percentage:"))
PF_Percentage = eval(input("Enter PF Percentage:"))

HRA_Amount = (Basic_Salary * HRA_Percentage) /100
DA_Amount = (Basic_Salary * DA_Percentage )/100
PF_Amount = (Basic_Salary * PF_Percentage) /100

Gross_Salary = Basic_Salary + HRA_Amount + DA_Amount
Net_Salary = Gross_Salary - PF_Amount

print(f'''
Employee ID :{Employee_ID}
Employee Name :{Employee_Name}
Basic Salary :{Basic_Salary}
HRA Amount :{HRA_Amount}
DA Amount :{DA_Amount}
PF Deduction :{PF_Amount}
Gross Salary :{Gross_Salary}
Net_Salary :{Net_Salary}

''')