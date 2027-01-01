product_details = {'pid':101,'pname':'Laptop','mrp':75000}
print(product_details.values())   #dict_values([101, 'Laptop', 75000])
print(product_details.keys())     #dict_keys(['pid', 'pname', 'mrp'])
print(product_details.items())   #dict_items([('pid', 101), ('pname', 'Laptop'), ('mrp', 75000)])

product_details.update(ram='8gb',storage='12gb')
product_details.update(pname='mobile')
print(product_details)


#fromkeys
students = ['vaish','sakii','ganesh','aish']
marks = dict.fromkeys(students,0)
print(marks)
