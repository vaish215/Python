#Task 4: Employee Email ID Generator

Employee_first_name =input("Enter Employee First Name :")
Employee_last_name = input("Enter Employee Last NAme :")
Department_name = input("Enter Department name :")
Company_domain = input("Enter Company Domain :")

#1.	Remove spaces from the beginning and end of all inputs.
Name = Employee_first_name.strip(),Employee_last_name.strip(),Department_name.strip(),Company_domain.strip()

#2.	Convert the first name and last name into lowercase.
fisrt_name = Employee_first_name.lower()
last_name = Employee_last_name.lower()

#3.	Convert the department name into title case.
Title= Department_name.title()

#4.	Generate an email ID using the first name, last name, and company domain.
#Format: firstname.lastname@company.com

email_id = f'{fisrt_name}.{last_name}@{Company_domain}.com'
print(email_id)

#5.	Print the employee's full name in title case.
full_name = (Employee_first_name.title()) +" " +(Employee_last_name.title())
print(full_name)


#6.	Count the total characters in the generated email ID.
print(len(email_id))

#7.	Display every character of the email ID using a for loop
for i in email_id:
    print(i)