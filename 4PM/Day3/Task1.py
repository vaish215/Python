message = "  Python Programming Is Fun And Python Is Powerful  "

#1. Print the original string.
print("1.",message)

#2. Print the length of the string.
print("2.",len(message))

#3. Remove spaces from both ends of the string.
print("3.",message.strip())

#4. Convert the string to uppercase.
print("4.",message.upper())

#5. Convert the string to lowercase.
print("5.",message.lower())

#6. Convert the string to title case.
print("6.",message.title())

#7. Convert the string to sentence case.
print("7.",message.capitalize())

#8. Count how many times "Python" appears in the string.
print("8.",message.count("Python"))

#9. Find the first position of the word "Programming".

print("9.",message.index("Programming"))

#10. Find the last position of the word "Python".
print("10.",message.rindex("Python"))

#11. Replace "Fun" with "Interesting".
print("11.",message.replace("Fun","Interesting"))

#12. Check whether the string starts with "Python" after removing leading spaces.
name = message.lstrip()
print("12.",name.startswith("Python"))

#13. Check whether the string ends with "Powerful" after removing trailing spaces.
name2 = message.rstrip()
print("13.",name2.endswith("Powerful"))

#14. Split the string into a list of words and print the result.
print("14.",message.split())

#15. Join the words from the split result using a hyphen (-).
print("15.","-".join(message.split()))

#16. Print the first 6 characters.
print("16.",message[:6])

#17. Print the last 9 characters.
print("17.",message[-9:])

#18. Print characters from index 7 to index 17.
print("18.",message[7:18])

#19. Print every second character from the string.
print("19.",message[::2])

#20. Reverse the string using slicing.
print("20.",message[::-1])

#21. Print the character at index 5.
print("21.",message[5])

#22. Print the character at index -3.
print("22.",message[-3])

#23. Check whether "Programming" is present in the string using the string membership operator.
print("23.","Programming" in message)

#24. Remove the extra spaces at the beginning and end, then print the cleaned string.
st = message.strip()
print("24.",st)

#25. Use a for loop to print each character of the cleaned string on a separate line.
for i in st:
    print(i)





#PART B: LIST OPERATIONS
tools = ["Python", "SQL", "Excel", "Power BI", "Tableau", "Python", "NumPy", "Pandas"]

#26. Print the complete list.
print("26.",tools)

#27. Print the number of elements in the list.
print("27.",len(tools))

#28. Print the first element.
print("28.",tools[0])

#29. Print the last element.
print("29.",tools[-1])

#30. Print the first four elements using slicing.
print("30.",tools[:4])

#31. Print the last three elements using slicing.
print("31.",tools[:-4:-1])


#32. Print the elements from index 2 to index 5.
print("32.",tools[2:5])


#33. Print every second element using slicing.
print("33.",tools[::2])


#34. Reverse the list using slicing and print the result.
print("34.",tools[::-1])


#35. Count how many times "Python" appears in the list.
print("35.",tools.count("Python"))


#36. Find the index of "Excel".
print("36.",tools.index("Excel"))


#37. Add "PowerPoint" to the end of the list.
tools.append("PowerPoint")
print("37.",tools)


#38. Insert "MySQL" at index 2.
tools.insert(2,"MySQL")
print("38.",tools)


#39. Extend the list with ["Matplotlib", "Seaborn"].
new_tools = ["Matplotlib", "Seaborn"]
tools.extend(new_tools)
print("39.",tools)


#40. Remove "Tableau" from the list.
tools.remove("Tableau")
print("40.",tools)


#41. Remove and print the last element using pop().
tools.pop()
print("41.",tools)


#42. Sort the list alphabetically and print it.
tools.sort()
print("42.",tools)


#43. Reverse the current list using the reverse() method and print it.
tools.reverse()
print("43.",tools)


#44. Copy the current list and print the copy.
nh = tools.copy()
print("44.",nh)


#45. Clear the copied list and print it.
nh.clear()
print("45.",nh)


#46. Use a for loop to print each tool on a separate line.
for i in tools:
    print("46.",i)


#47. Use a for loop to print each tool in uppercase without changing the original list.
for i in tools:
    print("47.",i.upper())


#48. Use a for loop to print each tool along with its character count.
for i,v in enumerate(tools):
    print("48.",v,len(v))


#49. Use the index positions to print the second, fourth, and sixth elements.
print("49.",tools[1])
print("49.",tools[3])
print("49.",tools[5])


#50. Use the join() method to display all current list elements in one line separated by " | ".
print("50."," | ".join(tools))


