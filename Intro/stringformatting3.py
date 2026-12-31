#WAP to Generate Salary slip
Employee_NAme = input("Enter Employee Name: ")
Basic_Salary = int(input("Enter Basic Salary:"))
HRA = Basic_Salary *20/100
DA = Basic_Salary *10/100
Gross_Salary = Basic_Salary + HRA + DA
tax = Gross_Salary *8/100
Net_salary = Gross_Salary- tax
print(f'''
Employee Name :{Employee_NAme}
Basic Salary : {Basic_Salary}
HRA:{HRA}
DA:{DA}
tax:{tax}
Net_salary:{Net_salary}''')