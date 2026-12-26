#Task 2: Bank Transaction Reference Generator

Customer_name = input("Enter Customer NAme :")
Account_number = input("Enter Account number :")
Transaction_type = input("Enter Transaction Type :")
Branch_name = input("Enter Branch Name :")

#1.	Remove extra spaces from the customer name and branch name.
Name = Customer_name.strip()
NAme = Branch_name.strip()

#2.	Convert the customer name into uppercase.
Upper = Customer_name.upper()

#3.	Convert the transaction type into lowercase.
Lower = Transaction_type.strip().lower()

#4.	Extract the last four characters of the account number.
print(Account_number.strip()[-4:])


#5.	Generate a reference string using the first three characters of the customer name, 
# the last four characters of the account number, and the transaction type.
string = (Customer_name[:3] + Account_number[-4:] + Transaction_type)


#6.	Print each character of the generated reference string using a for loop.
for i in string:
    print(i)