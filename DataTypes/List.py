'''
list :-

syntax:
    var[v1,v2,v3,.......]

'''


num = 10
"""numbers = [10,20,30,40]
name ="vaish"
names =["vaish","sakii","pooja"]
print(type(num))
print(type(numbers))
print(type(name))
print(type(names))

#create a list of courses
courses=["web development","data analytics","data science","machine learning"]
print(type(courses))"""

'''
ordered:
'''
"""num = [10,20,30]
print(num)

numbers = {10,20,30,40}
print(numbers)# set unordered"""

'''
mutable:
'''
"""numb = [10,30,58,20]
numb[2] = 50
print(numb)

numbs = (10,20,58,30)# tuple immutable
#numbs [2] = 50
print(numbs)"""

'''
Heterogenous collection of elements
'''
name = [10,20.4,"vaish",[1,2,3],(45,67),{23,56,78}]
print(name)

#names = {10,20.4,"vaish",[1,2,3],(45,67),{23,56,78}}
#print(names)

'''
duplicates are allowed
'''
"""ch = ["vaish","sakii","vaidehi","vaish"]
print(ch)

chs = {"vaish","sakii","vaidehi","vaish"}
print(chs) #in set duplicates are not allowed"""



'''
indexing : -----> single element
    var[index]

slicing : --------> multiple element
    var[startindex:endindex:stepvalue]
'''

numers=[10,20,30,40,50,60]
print(numers[1])
print(numers[1:4:1])

print(numers[-2:-5:-1])


salary = [10000,20000,30000,40000,50000,60000]
print(salary[3])
num = salary[-2] + (salary[-2] * 5/100)
print(num)

nums = salary[1:-1]
print(nums)

num =salary[-1::-2]
print(num)

numbers = [10,20,[11,22,33,44,[1,2,3,4,5],55,66],30,40,50,60,70,]
#Indexing
print(numbers[1])
print(numbers[3])
print(numbers[2][1])
print(numbers[2][6])
print(numbers[2][4][2])

#Slicing
print(numbers[-5:-2])
print(numbers[2][1:4])
print(numbers[2][4][1:-1])

#Methods : -----
#---------

#add
numbers =[10,20,30,50,60]
#append :- Append object to the end of list
numbers.append(70)
print(numbers)

numbers =[10,20,30,50,60]
#insert:- Insert object before index
numbers.insert(3,'40')
print(numbers)

numbers =[10,20,30,50,60]
#extend :-Extend list by appending elements from the iterable. 
numbers.extend([70,80,90])
numbers.extend(["vaish","sakii"])
print(numbers)




#How to delete data
numbers = [10,20,30,40,50,20,70]
#remove() ----Remove first occurrence of value.
#             -Raises ValueError if the value is not present
"""numbers.remove(20)
print(numbers)"""

#pop()-----Remove and return item at index (default last).
#       ---Raises IndexError if list is empty or index is out of range.
numbers = [10,20,30,40,50,20,70]
numbers.pop(-3)
print(numbers)



#update: - by using indexing and slicing
numbers= [10,20,30,405,50,60]
'''
var[index] =uvalue
'''
numbers[3] = 40
print(numbers)
'''
var[SI:EI:SV] = [v1:v2:v3]
'''
numbers =[10,20,30,400,500,600,70,80]
numbers[3:-2]=[40,50,60]
print(numbers)


numbers =[10,20,30,400,500,600,70,80]
numbers[3:-2]=[]
print(numbers)



#Example:-
cities = ["pune","nagpur","nashik","amaravati","sambhaji nagar"]
cities.append("mumbai")
print(cities)

cities.insert(1,"satara")
print(cities)

cities.remove("amaravati")
print(cities)

print(cities.pop())

cities.pop(1)
print(cities)

print(cities[0])

cities[2] = "sangali"
print(cities)



numbers=[1,2,3,4,5,6,7]
#WAP to print list of square of all numbers from list
list = []
for i in numbers:
    list.append(i**2) 
print(list)



students = ["harish bhosale","rajesh raut","kunal kale","rahul bhagat","vishal butle"]
#new list ---->[]
list =[]
for i in students:
    list.append(i.title()) 
print(list)



salary = [10000,20000,30000,40000,50000,60000]
#WAP to print list of new_salary after increment ---->2000
list =[]
for i in salary:
    list.append(i+2000) 
print(list)


numbers = [11,22,33,44,55]
print(numbers[2])
print(numbers[::-1])
numbers.append(66)
print(numbers)
numbers.remove(44)
print(numbers)
print(numbers.pop(1))
numbers.extend([77,88,99])
print(numbers)
numbers.insert(1,100)
print(numbers)


