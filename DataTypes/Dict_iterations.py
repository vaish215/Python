revenue = {
    'jan' : 300000,
    'Feb' : 250000,
    'Mar' : 350000,
    'April' : 400000,
    'May' : 100000
}

#WAP to cal Total Revenue
total_revenue = 0
for key in revenue:
    total_revenue += revenue[key]
print("Total Revenue :", total_revenue)


# WAP to cal avg revenue
total_revenue = 0
count = 0
for i in revenue.values():
    total_revenue += i
    count += 1
avg_revenue = total_revenue / count if count > 0 else 0
print("Average Revenue :", avg_revenue)


#WAP to print month with revenue less than 300000
for key,value in revenue.items():
    if value < 300000:
        print(key)


#WAP to print list of name of months ------>GT 300000
month = []
for key, value in revenue.items():
    if value > 300000:
        month.append(key)
print(month)



#WAP to print list of month name of high reve and low rev 
#high >310000
high_rev = []
low_rev = []
for key, value in revenue.items():
    if value >310000:
        high_rev.append(key)
    else:
        low_rev.append(key)
print("High Revenue Months :", high_rev)
print("Low Revenue Months :", low_rev)


student_marks = {
    "Amit" :78,
    "Priya" :35,
    "Rahul" : 65,
    "Sneha" :29,
    "Rohit" : 90,
    "Pooja" :42,
    "Vikas" :18,
    "Neha" : 55,
    "Akash" :38,
    "Kiran" :82
}

count = 0
for key in student_marks:
    count += 1
print("Total Students: ",count)


count = 0
for key,value in student_marks.items():
    if value >40:
        count += 1
print("Total Students: ",count)


pass_stu = []
fail_stu = []
for key,value in student_marks.items():
    if value >40:
        pass_stu.append(key)
    else:
        fail_stu.append(key)
print("Pass Students: ",pass_stu)
print("Fail Students: ",fail_stu)


