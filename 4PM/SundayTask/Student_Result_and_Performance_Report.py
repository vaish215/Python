
# Student Result and Performance Report

student_name = input("Enter Student Name: ")
roll_number = input("Enter Roll Number: ")

sub1 = float(input("Enter marks in Subject 1: "))
sub2 = float(input("Enter marks in Subject 2: "))
sub3 = float(input("Enter marks in Subject 3: "))
sub4 = float(input("Enter marks in Subject 4: "))
sub5 = float(input("Enter marks in Subject 5: "))


total_marks = sub1 + sub2 + sub3 + sub4 + sub5
maximum_marks = 500
percentage = (total_marks / maximum_marks) * 100
average_marks = total_marks / 5
marks_lost = maximum_marks - total_marks


print("\n======= STUDENT RESULT REPORT =======")

print(f'''Student Name       : {student_name}
Roll Number        : {roll_number}''')

print("-------------------------------------")

print(f'''Subject 1 Marks    : {sub1}
Subject 2 Marks    : {sub2}
Subject 3 Marks    : {sub3}
Subject 4 Marks    : {sub4}
Subject 5 Marks    : {sub5}''')

print("-------------------------------------")

print(f'''Total Marks        : {total_marks}
Maximum Marks      : {maximum_marks}
Percentage         : {percentage:.2f}%
Average Marks      : {average_marks:.2f}
Marks Lost         : {marks_lost}''')

print("=====================================")
