'''
Data-Type :
In programming, a data type defines the kind of value a variable can store and 
how the computer interprets that value.It also determines which operations can 
be performed on the data.

1.fundamental :
    int
    float
    complex
    str
    bool
2.collective:
    list
    tuple
    set
    frozenset
    dict
    range

int :- 
    whole numbers 
    n= 10
    print (type(n))

float :- 
    decimal numbers 
    n= 10.8
    print (type(n))

complex:-
    collection of real and imaginary number.
    n=10+4j
    print (type(n))

str:
    it is collection of characters in single,double or triple quotes .
    it is used to represent text.
syntax :
    var = "char"

'''

"""course = "data analytics"
print(type(course))"""


'''
Index Number :
    two types of indexing
    1.forward 
    2.reverse

    it is used to access characters from str.

accessing char from str :-
    1.indexing :
        used to access single element
    2.slicing :
        used to access sub-string
        syntax:
            var[strt_index:end_index:step_value]
        
        start_index : slicing will start from SI
        end_index : slicing ends before EI
        step_value : 

        
'''



"""name ='vaish'
print(name[2])"""



"""course = "Web development"
print(type(course))
print(course[2])
print(course[4])
print(course[-13])"""



"""city = "Rameshwarm"
print(city[:3:])
print(city[2:6:])
print(city[-2:-5:-1])
"""


"""institute = "The Kiran Academy"
print(type(institute))
print(institute[:4:])
Name = institute[4:10:]
print(Name)
print(institute[-1:-8:-1])
print(institute[-9:3:-1])
#print(institute[-7:len(institute):])
print(institute[-7::])
#print(institute[2:(-len(institute)+1):-1])
print(institute[2::-1])"""



#Default values 
#start index ----> forward (SI=0 )
#start index -----> reverse (SI=-1)
#End index ------> forward (EI=len(string))
#End index ------> reverse (EI=-len(string)+1)
#step value -----> 1 by default

name = "rajeshkumar"
#start index ----> forward (SI=0 )
"""print(name[2:-5:1]) #jesh
print(name[:-5:1])   #rajesh"""


#start index -----> reverse (SI=-1)
"""print(name[-3:-7:-1])  #mukh
print(name[:-7:-1])  #ramukh"""

"""
lang = "Python Programming Language"
print(lang[:6])
print(lang[-8:])
print(lang[7:-9])
print(lang[:-9:-1])
print(lang[5::-1])
print(lang[::-1])

'''
Methods : reusable block of code .used to perform operations on data

syntax : 
        var.method()

'''
name = "Vaishnavi Bhandare"
print(name.upper()) #Return a copy of the string converted to uppercase.

print(name.lower())

institute ="the kiran academy"
print(institute.title())

institute ="the kiran academy"
print(institute.capitalize())

Name ="vaish"
print(Name.isalpha()) #Return True if the string is an alphabetic string, False otherwise.

num ="456"
print(num.isnumeric()) #Return True if the string is a numeric string, False otherwise.

num2 ="vaish123"
print(num2.isalnum()) #A string is alpha-numeric if all characters in the string 
#are alpha-numeric and there is at least one character in the string.
"""
"""spa ="  "
print(spa.isspace()) #Return True if the string is a whitespace string, False otherwise.

institute ="the keeran academy"
print(institute.replace("ee","i")) #Return a copy with all occurrences of substring old replaced by new.

name="vaishnavi"
print(name.index("s"))
print(name.index("a",2))

name ="vijay vinay verma"
print(name.replace("v","R",2))#count"""


name ="vijay vinay verma"
print(name.split())
print(name.split("a"))

"""
institute ="the kiran academy"
print(institute.startswith("t"))
print(institute.startswith("k",4))

print(institute.endswith("academy"))
print(institute.endswith("m"))
print(institute.endswith("y"))

name ="vijay vinay verma"
print(name.count("v"))
print(name.count("i"))"""

"""institute ="the kiran academy"
print(institute.count("a"))
print(institute.count("a",-8))
print(institute.count("a",4,-7))"""


"""print("-".join(["vaish","sakii","abc"]))

name=["vaish","sakii","abc"]
print(" ".join(name))


institute ="the kiran academy"
print(institute.center(100,"-"))"""

institute ="    the kiran  academy"
print(institute.strip("a"))
print(institute.rstrip("academy"))
print(institute.lstrip("the"))




