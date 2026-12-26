#Task 6: Course Enrollment Certificate Generator

Student_full_name = input("Enter Student full name :")
Course_name = input("Enter Course NAme :")
Institute_name = input("Enter Institute name :")
Enrollment_ID = input("Enter Enrollment Id :")
Training_mode = input("Enter Training Mode :")

#1.	Remove unnecessary spaces from all inputs.
print(Student_full_name.strip())
print(Course_name.strip())
print(Institute_name.strip())
print(Enrollment_ID.strip())
print(Training_mode.strip())

#2.	Convert the student name into title case.
print(Student_full_name.title())

#3.	Convert the course name into title case.
print(Course_name.title())

#4.	Convert the institute name into uppercase.
print(Institute_name.upper())

#5.	Convert the training mode into lowercase.
print(Training_mode.lower())

#6.	Generate a certificate heading using string concatenation.
Certificate_Heading = Student_full_name + Course_name +Institute_name +Enrollment_ID

#7.	Print the total length of the enrollment ID.
print(len(Enrollment_ID))

#8.	Display the enrollment ID character by character using a for loop.
for i in Enrollment_ID:
    print(i)

