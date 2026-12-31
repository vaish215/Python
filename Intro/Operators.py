#Arithmetic OPerators

n1 = 20
n2 = 3
#print(n1-n2)
#print(n1/n2) #division ----- return float value
#print(n1//n2) #floor division ------- returns int value

n1 = -10
n2 = 3
#print(n1//n2) #returns lowest int value


s1 ="vaish"
s2 = "divya"
#print(s1-s2)

#print(dir(s1))

l1 =[10,20,30]
l2 =[40,80,40]
#print(l1-l2)
#print(dir(l1))

set1 ={10,20,30}
set2 ={50,60,40}
#print(set1-set2)

tup1 = (10,20,40)
tup2= (30,50,60)
#print(tup1 - tup2)

#print(l1*8)


#**----- Power
n1 =3
#print(n1**2)

# % -------Returns reamainder
n1 = 10
n2 = 3
#print(n1%n2)

#Comparison Operator
"""n1 = 10
n2 = 3
print(n1>n2)
print(n1<n2)
print(n1>=n2)
print(n1<=n2)
print(n1==n2)
print(n1!=n2)
"""

#Assignment Operator
"""num=20
num += 4
print(num) 

mul = 30
mul *= 3
print(mul)

sub = 30 
sub -= 5
print(sub)

div = 20
div /= 2
print(div)

mod =35
mod %= 5
print(mod)"""

# WAP to cal new_salary after 10% increment
"""salary = float(input("Enter salary :"))
salary += (salary * 10/100)
print(salary)"""


#Logical Operators

#Logical or
"""attendance = int(input("Enter Attendance :"))
mock = int(input ("Enter Mocks Attended :"))
print (attendance >= 90)
print(mock >= 10)
print(attendance>=90 or mock >=10)"""


"""#Logical and
username = input("Enter user name:")
password = input("Enter password :")
print (username == "vaish")
print(password == '1234')
print(username == "vaish" and password == '1234' )

#Membership operator
list = [10,20,30,40]
print(50 in list )
print(20 in list)
print (200 not in list)"""

#Identity Operators

"""l1 =[10,20,30,40]
l2 =[10,20,30,40]
print(l1 is l2)
print(l1 is not l2)
print(f'id of l1 is {id(l1)}')
print(f'id of l2 is {id(l2)}')
print(l1 == l2)"""


"""l1 = 300
l2 = 300
print(l1 is l2)
print(l1 is not l2)
print(f"id of l1 is {id(l1)}")
print(f'id of l2 is {id(l2)}')
print(l1 == l2)
"""

#Binary 
"""num = 30
print(bin(num)) #Return the binary representation of an integer

n1 = 1010
print(n1)

n2 = 0b1010
print(n2)"""

#Bitwise OPerator
#Bitwise &
"""n1 =20
n2 =30
print(n1 & n2 )
print(bin(n1))
print(bin(n2))

n3 =10
n4 =30
print(n3 & n4 )
print(bin(n3))
print(bin(n4))"""

#Bitwise | 
#Bitwise ^ (xor)
"""n2 =20
n3 =10
n4 =30
print(bin(n2))
print(n3 ^ n4 )"""


# left shift <<
"""num =10
print(bin(num))
result = num << 1
print(result)
print(bin(result))

# right shift >>
num =10
print(bin(num))
result = num >> 1
print(result)
print(bin(result))"""


"""x = None 
print( x is None)"""


"""nums = [4, 5, 4, 6]
print(nums.index(4))
nums = [1, 2, 2, 3]
nums.remove(2)
print(nums)
a = [1, 2]
b = [3]
print(a + b)
nums = [0] * 3
print(nums)
squares = [x * x for x in [1, 2, 3]]
print(squares)"""

s={'instagram','twitter','facebook'}
print(s.pop())
print(s)