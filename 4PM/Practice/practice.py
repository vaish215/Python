"""x = "vaish"
x = 10

print (x)"""

"""#WAP to perform arithmetic operations
num1 = eval(input("Enter a number1:"))
num2 = eval(input("Enter num2:"))
#Addition
sum = num1 + num2
print (sum)
#multiplication
multi = num1 * num2
print(multi)
"""
sentence = "Python programming is interesting and useful for data analytics."

# 1. Extract the word "Python" from the sentence.
q1 = sentence[:6]
print("1:", q1)

# 2. Extract the word "programming" using positive indexing and slicing.
q2 = sentence[7:18]
print("2:", q2)

# 3. Extract the word "interesting" from the sentence.
q3 = sentence[22:33]
print("3:", q3)

# 4. Extract the word "useful" using negative indexing and slicing.
q4 = sentence[-25:-19]
print("4:", q4)

# 5. Extract "data analytics" from the sentence.
q5 = sentence[49:]
print("5:", q5)

# 6. Print the first 15 characters of the sentence.
print("6:", sentence[:15])

# 7. Print the last 15 characters of the sentence.
print("7:", sentence[-15:])

# 8. Extract every second character from the sentence.
q8 = sentence[::2]
print("8:", q8)

# 9. Print the sentence in reverse order using slicing.
print("9:", sentence[::-1])

# 10. Extract "gramming" from "programming" using slicing.
q10 = sentence[10:18]  # Or from the extracted word: q2[3:]
print("10:", q10)

# 11. Extract "analytics" using negative indexing and slicing.
q11 = sentence[-9:]
print("11:", q11)

# 12. Print characters from index 7 to index 25, excluding index 25.
print("12:", sentence[7:25])

# 13. Extract "is interesting" from the sentence.
q13 = sentence[19:33]
print("13:", q13)

# 14. Print every third character starting from index 0.
print("14:", sentence[0::3])

# 15. Extract "Python programming" using slicing.
q15 = sentence[:18]
print("15:", q15)

print(sentence[49:-1])
print(sentence[-26:-20])

print("  hi".lstrip())

s = 'abcdef'
print(s[::2])

s = "Python"
print(s[2:2])