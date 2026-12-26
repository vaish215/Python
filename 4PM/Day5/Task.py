# Python Practice Questions â€“ If-Else

# Question 1: Separate High and Low Stock Products
quantity = [5, 45, 12, 80, 25, 100, 8, 60, 15, 35]


# Write a Python program to divide product quantities into two separate lists.

# Requirements:
# 1. Create low_stock and high_stock lists.
# 2. If quantity is less than 20, store it in low_stock.
# 3. Otherwise, store it in high_stock.
# 4. Print both lists.
# 5. Calculate the total quantity of products in each list using a for loop.

low_stock = []
high_stock =[]
for stock in quantity:
    if stock < 20:
        low_stock.append(stock)
    else:
        high_stock.append(stock)
print(f"Low stock :{low_stock}")
print(f"High stock :{high_stock}")

total_low = 0
for st in low_stock:
    total_low += st

total_high = 0
for hg in high_stock:
    total_high += hg
    
print(f"Total quantity in low stock :{total_low}")
print(f"Total quantity in high stock :{total_high}")


# Question 2: Separate Emails Based on Format
emails = [    "student@gmail.com",    "vaibhavgmail.com",    "admin@yahoo.com",    "test@",    "user123@gmail.com",    "hello@outlook.com",    "abc.com",    "data@company.in",    "@gmail.com",    "python@yahoo.com"]


# Write a Python program to separate emails into valid_emails and invalid_emails.

# Requirements:
# 1. If an email contains @ and ., and the @ appears before the ., store it in valid_emails.
# 2. Otherwise, store it in invalid_emails.
# 3. Print both lists and their counts.


valid_emails =[]
invalid_emails =[]
for email in emails:
    if "@" in email and "." in email and email.index("@") < email.index("."):
        valid_emails.append(email)
    else:
        invalid_emails.append(email)

print("\nValid Emails:", valid_emails)
print("Valid Emails Count:", len(valid_emails))

print("Invalid Emails:", invalid_emails)
print("Invalid Emails Count:", len(invalid_emails))



# Question 3: Separate Numbers Based on Divisibility
numbers = [120, 145, 230, 333, 450, 567, 680, 725, 810, 999]


# Write a Python program to separate numbers into two lists.

# Requirements:
# 1. Create divisible_numbers and other_numbers.
# 2. If a number is divisible by both 5 and 10, store it in divisible_numbers.
# 3. Otherwise, store it in other_numbers.
# 4. Print both lists.
# 5. Calculate the sum of numbers in divisible_numbers.

divisible_numbers =[]
other_numbers =[]
for num in numbers:
    if num % 5 == 0 and num % 10 == 0:
        divisible_numbers.append(num)
    else:
        other_numbers.append(num)
print(f"\nDivisible numbers :{divisible_numbers}")
print(f"Other numbers :{other_numbers}")

total_sum = sum(divisible_numbers)
print("Sum of divisible numbers:", total_sum)



# Question 4: Separate Employee Names Based on Name Length
names = [    "Amit", "Priyanka", "Raj", "Vaibhav",    "Sneha", "Christopher", "Neha", "Akash",    "Rohit", "Anushka"]


# Write a Python program to separate names into two lists.

# Requirements:
# 1. Create short_names and long_names.
# 2. If the length of a name is greater than 5 characters, store it in long_names.
# 3. Otherwise, store it in short_names.
# 4. Print both lists.
# 5. Count how many names in long_names start with a vowel (a, e, i, o, u). Ignore uppercase/lowercase differences.


short_names =[]
long_names =[]
for name in names :
    if len(name) >5:
        
        long_names.append(name)
    else:
        short_names.append(name)
print(f"\nLong names :{long_names}")
print(f"short names :{short_names}")

vowels = ("a", "e", "i", "o", "u")
vowel_count = 0

for name in long_names:
    if name.lower().startswith(vowels):
        vowel_count += 1

print("Count of long names starting with a vowel:", vowel_count)


# Question 5: Separate Orders Based on Delivery Charges
order_amounts = [250, 1200, 750, 2000, 450,1800, 999, 3000, 600, 1500]


# Write a Python program to calculate delivery charges and separate orders into two lists.

# Requirements:
# 1. Create free_delivery and paid_delivery lists.
# 2. If the order amount is greater than or equal to â‚¹1,000, add it to free_delivery.
# 3. Otherwise, add it to paid_delivery.
# 4. For orders with paid delivery, calculate a delivery charge of â‚¹50 and print the final amount after adding the charge.
# 5. Calculate the total revenue from all orders, including delivery charges.



free_delivery =[]
paid_delivery = []
delivery_charge = 50
total_revenue = 0

for amt in order_amounts:
    if amt >= 1000 :
        free_delivery.append(amt)
        total_revenue += amt
    else:
        paid_delivery.append(amt)
        final_amount = amt + delivery_charge
        print(f'Final amount:{final_amount}')
        total_revenue += final_amount

print("\nFree Delivery Orders:", free_delivery)
print("Paid Delivery Orders:", paid_delivery)
print(f"Total Revenue (including delivery charges): ₹{total_revenue}")







