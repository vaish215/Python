'''
set :
    it is a comma sep. values within {}

syntax
variable_name = {value1, value2, value3, ...}

'''

numbers = {10,20,30,40}
print(type(numbers))

#unordered collection of unique elements
#mutable:
numbers ={10,20,30}
numbers.add(40)
print(numbers)

#Heterogeneous collection of Immutable elements
#numbers = {10,2.5,"Harish",(10,20,30),{1,2,3}}
#print(numbers)


#operations ------->methods
#add :-
students = {"kushal","tushar","rajesh"}
students.add("pavan")

#remove:-
students = {"kushal","tushar","rajesh"}
students.remove("kushal")
print(students)


#discard:-
students = {"kushal","tushar","rajesh"}
students.discard("tushar")
print(students)

#clear:-
students = {"kushal","tushar","rajesh"}
students.clear()
print(students) #set()

l = list()
print(type(l))
t = tuple()
print(type(t))
s = set() # creating empty set 
print(type(s))

#intersection:-
s1 = {10,20,30,40,50}
s2 = {40,50,60,70,80}
s3 = [40,99,77,66]
s = s1.intersection(s2,s3)
print(s)

#difference :-
s1 = {10,20,30,40,50}
s2 = {40,50,60,70,80}
print(s1.difference(s2))
print(s2.difference(s1))

#symmetric_difference:-
s1 = {10,20,30,40,50}
s2 = {40,50,60,70,80}
print(s1.symmetric_difference(s2))

#intersection_update
s1 = {10,20,30,40,50}
s2 = {40,50,60,70,80}
s1.intersection_update(s2)
print(s1)

#difference_update
s1 = {10,20,30,40,50}
s2 = {40,50,60,70,80}
s1.difference_update(s2)
print(s1)


#union
s1 = {10,20,30}
s2 = {40,50,60}
s = s1.union(s2)
print(s)

#update
s1 = {10,20,30}
s2 = {40,50,60}
s1.update(s2)
print(s1)

#issuperset
#issubset
s1 = {10,20,30,40,50}
s2 = {20,30}
print(s1.issuperset(s2))
print(s2.issubset(s1))


#Task
product = {"Laptop","Mouse","Keyboard","Monitor","Printer"}
product.add("Webcam")
print(product)
product.update(["speaker","Headphone","USB","cable"])
print(product)
product.remove("Printer")
print(product)
product.discard("Mouse")
print(product)
product.add("Laptop Bag")
print(product)


email = {"vaibhav@gmail.com","rahul@gmail","pavangmail.com",
         "rajgmail.com","h@gmail.com","rahul567@gmail.com",
         "harish89@gmail.com"}

#WAP to iterate all emails from set
for i in email:
    print(i)

#WAP to count total number of emails in given set??
count = 0
for mail in email:
    count += 1
print(count)

#WAP to print emails without @
for mail in email:
    if "@" not in mail:
        print(mail)

#WAP to print set of valid email and list of invalid email
valid_email = set()
invalid_emial = []
for mail in email:
    if mail.endswith("@gmail.com") :
        valid_email.add(mail)
    else:
        invalid_emial.append(mail)
print("Valid Emails :",valid_email)
print("Invalid Emails :",invalid_emial)






