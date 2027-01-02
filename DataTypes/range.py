'''
range- 
    used to generate sequence of whole numbers.

syntax :
    range(start,stop,step)

start : start
stop : stop before stop value
step : diff

'''
r = range(1,5,1)
print(r)
for num in r:
    print(num)

#WAP to print numbers from 20-40
for num in range(20,41,1):
    print(num)

#WAP to print numbers from 20-10
for num in range(20,9,-1):
    print(num)


