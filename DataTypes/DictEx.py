''' 
csv file --->
--------

Dict:-
    It is a comma sep key and value pair within {}

syntax:
        var = {k1:v1,k2:v2,....}


'''
raj_details = {'roll':23,'name':'raj patil','mobile':2354678135,'course':'DA'}
print(type(raj_details))

square ={2:4,3:9,4:16}
print(type(square))

course_details = {'course_name':'Python programming','duration':'5 month','fee':50000}
print(type(course_details))

'''
Key :- immutable and unique
    immutable --> int,float,str,bool,tuple
    mutable -->list,set,dict

'''

marks = {1:89,2:45,3:97}
emp_sal ={'jayesh jadhav':50000,'ram yadav':70000,'arun patil':45000}
oop_chapter ={1.1:'intro',1.2:'class and object',1.3:'file handling'}


marks = {1:89,2:45,3:97,2:87}
print(marks)

'''
value --> mutable or immutable and duplicated are allowed

'''
student ={'roll':24,
          'name':'rajesh yadav',
          'percentage':48.95,
          'courses':["DA","DS","ML","AI"],
          'marks':{"python":67,"java":87,"c":65},
          "age":24}

print(student)

employee = {
    'emp_id':201,
    'emp_name':'vaish',
    'department':["HR","IT","cyber security"],
    'salary':4500.0,
    'performance':{'communicaton':85,'technical':98,'teamwork':87},
    'age':45
}

print(employee)

order_details = {
    'order_id':301,
    'customer_name':'anit patil',
    'total_amount':12500.0,
    'products':["laptop","mouse","keyboard"],
    'payment_details':{'method':'UPI',"status":"paid","quantity":5}
}
print(order_details)

'''
How to access data from dict
syntax :
    var[key]   #return value

method :
    var.get(key)    #return value

'''

print(employee['age'])
sal = employee['salary']
print(sal)

print(employee.get('name'))

print(employee.get('emp_id','invalid key'))


employee = {
    'emp_id':201,
    'emp_name':'vaish',
    'salary':4500.0,
    'age':45
}

'''
how to add data ???

syntax :
    var[key] = value
'''

employee['department'] = "HR"
employee['HRA_per'] = 8
print(employee)


'''
delete:
-------

var.pop(key)
var.popitem()

'''

print(employee.pop('emp_id')) #returns value
print(employee.popitem())  #returns tuple (key,value)
print(employee)





