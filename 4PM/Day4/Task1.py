#Task 1: Student Names List
students = ["Rahul", "Sneha", "Amit", "Priya", "Rohit"]

#1. Print all student names using a for loop.
for i in students:
    print(i)


#2. Print each student's name in uppercase.
for i in students:
    print(i.upper())

#3. Print each student's name along with its length.
for i in students:
    print(i,len(i))

#4. Add "Neha" at the end of the list using append().
students.append("Neha")
print(students)

#5. Add "Karan" at index 2 using insert().
students.insert(2,"Karan")
print(students)

#6. Extend the list with ["Pooja", "Vikas"] using extend().
students.extend(["Pooja", "Vikas"])
print(students)

#7. Remove "Amit" using remove().
students.remove("Amit")
print(students)

#8. Remove the last student using pop().
print(students.pop())

#9. Delete the student at index 1 using pop(index).
print(students.pop(1))

#10. Print the first, last, and middle elements using indexing.
print(students[0])
print(students[-1])
print(students[len(students)//2])

#11. Print the first three students using slicing.
print(students[:3])

#12. Print the list in reverse order using slicing.
print(students[::-1])




#Task 2: Product Price List

prices = [1200, 500, 2500, 800, 1500, 500, 3000]

#1. Print every price using a for loop.
for i in prices:
    print(i)

#2. Calculate the total price using a loop.
total =0
for i in prices:
    total  += i
print(total)

#3. Calculate the average price using a loop.

total = 0
for i in prices:
    total  += i
print(f"{total / len(prices):.2f}")


#4. Find the highest price using a loop.
highest = prices[0]
for i in prices:
    if i> highest:
        highest = i
print(highest)   


#5. Find the lowest price using a loop.
lowest = prices[0]
for i in prices:
    if i<lowest:
        lowest = i
print(lowest)


#6. Count how many times 500 appears using count().
print(prices.count(500))

#7. Find the index of 2500 using index().
print(prices.index(2500))


#8. Sort the prices in ascending order using sort().
prices.sort()
print(prices)

#9. Sort the prices in descending order using sort(reverse=True).
prices.sort(reverse=True)
print(prices)

#10. Reverse the original order using reverse().
prices.reverse()
print(prices)

#11. Copy the list using copy() and display both lists.
Copy_prices = prices.copy()
print(prices)
print(Copy_prices)

#12. Clear all elements from the copied list using clear().
Copy_prices.clear()







