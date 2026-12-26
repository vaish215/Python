## **Question 1: Employee Salary Processing**
emp_salary = [12000, 25000, 45000, 18000, 65000, 35000, 80000, 15000]

'''Problem statement:

Write a Python program to classify employee salaries and calculate revised salaries using a single `if-elif-else` chain.

1. If salary is below â‚¹20,000, add the original salary to `low_salary` and calculate a 15% increment.
2. If salary is between â‚¹20,000 and â‚¹40,000 (inclusive), add it to `medium_salary` and calculate a 10% increment.
3. Otherwise, add it to `high_salary` and calculate a 5% increment.
4. Store all revised salaries in `updated_salary`.
5. Print all four lists.'''
low_salary =[]
medium_salary =[]
high_salary =[]
updated_salary = []
for sal in emp_salary:
    if sal < 20000:
        low_salary.append(sal)
        sal+=sal *15/100
        
    elif sal <= 40000:
        medium_salary.append(sal)
        sal += sal * 10/100
        
    else:
        high_salary.append(sal)
        sal += sal*5/100

    updated_salary.append(sal)
print(f'''
Low salary :{low_salary}
Medium salary :{medium_salary}
High salary :{high_salary}
Updated salary :{updated_salary}

''')



## **Question 2: Product Discount Calculation**


product_prices = [500, 1200, 2500, 4500, 800, 6000, 1500, 3500]

'''Problem statement:
Write a Python program to classify products and calculate their final prices using a single `if-elif-else` chain.

1. If the price is below â‚¹1,000, add it to `low_price` and apply a 5% discount.
2. If the price is between â‚¹1,000 and â‚¹3,000 (inclusive), add it to `medium_price` and apply a 10% discount.
3. Otherwise, add it to `high_price` and apply a 15% discount.
4. Store the discounted prices in `final_prices`.
5. Print all lists.'''

low_price =[]
medium_price =[]
high_price=[]
final_prices =[]
for price in product_prices:
    if price < 1000:
        low_price.append(price)
        dis = price * 5/100
        
    elif price <=3000:
        medium_price.append(price)
        dis = (price * 10/100)
        
    else:
        high_price.append(price)
        dis = (price * 15/100)
        
    amt = price - dis
    final_prices.append(amt)

print(f'''
Low Prices :{low_price}
Medium prices :{medium_price}
High prices :{high_price}
Final prices :{final_prices}


''')


## **Question 3: Number Classification and Calculation**

numbers = [12, 7, 24, 15, 31, 40, 9, 18, 25, 50]

'''Problem statement:

Write a Python program to classify numbers and perform calculations using a single `if-elif-else` chain.

1. If a number is even, calculate its square and add the result to `even_results`.
2. If a number is odd and less than 20, calculate its cube and add the result to `small_odd_results`.
3. Otherwise, multiply the number by 2 and add the result to `large_odd_results`.
4. Print all three lists.'''
even_results = []
small_odd_results = []
large_odd_results = []
for num in numbers:
    if num %2 == 0:
        num = num ** 2
        even_results.append(num)
    elif num %2 != 0 and num < 20 :
        num = num ** 3
        small_odd_results.append(num)
    else:
        num = num * 2
        large_odd_results.append(num)
print(f'''
Even Result :{even_results}
Small odd Results :{small_odd_results}
Large odd Results :{large_odd_results}

''')

## **Question 4: Student Marks and Grades**
student_marks = [92, 35, 67, 48, 81, 29, 74, 56, 95, 40]
'''
Problem statement:

Write a Python program to classify student marks and calculate updated marks using a single `if-elif-else` chain.

1. If marks are 80 or above, add them to `excellent_students` and add 5 bonus marks.
2. If marks are between 40 and 79 (inclusive), add them to `average_students` and add 3 bonus marks.
3. Otherwise, add them to `failed_students` and add 10 grace marks.
4. Store the updated marks in `updated_marks`.
5. Print all lists.
'''

excellent_students = []
average_students = []
failed_students = []
updated_marks = []
for mark in student_marks:
    if mark >= 80:
        excellent_students.append(mark)
        bonus = mark + 5
    elif mark >40:
        average_students.append(mark)
        bonus = mark + 3
    else:
        failed_students.append(mark)
        bonus = mark + 10
    updated_marks.append(bonus)

print(f'''
Excellent Students :{excellent_students}
Average students :{average_students}
failed students :{failed_students}
updated students :{updated_marks}

''')


## **Question 5: Product Stock Management**
product_stock = [5, 25, 0, 60, 12, 100, 8, 35, 3, 75]

'''
Problem statement:
Write a Python program to classify product stock and calculate the required stock adjustments using a single `if-elif-else` chain.

1. If stock is zero, add it to `out_of_stock` and store `20` as the required restocking quantity.
2. If stock is between 1 and 20 (inclusive), add it to `low_stock` and calculate how many units are required to reach 20.
3. Otherwise, add it to `available_stock` and calculate the updated stock after a 10% increase.
4. Store the calculated quantities in `stock_adjustments`.
5. Print all lists.'''

out_of_stock = []
low_stock =[]
available_stock = []
stock_adjustments = []
for stock in product_stock:
    if stock == 0:
        out_of_stock.append(stock)
        adjustment = 20
    elif stock > 0 and stock <=20:
        low_stock.append(stock)
        adjustment = 20 - stock
        
    else:
        available_stock.append(stock)
        adjustment = stock + (stock * 10/100)
    stock_adjustments.append(adjustment)
print(f'''
Out of stock :{out_of_stock}
Low stock :{low_stock}
Available stock :{available_stock}
Stock adjusment :{stock_adjustments}


''')

