"""
str1 = "This is a college.\nWhere students learn and grow."
str2 = "This is a college.\t Where students learn and grow."
print(str1)
print(str2)
"""

# concatenation of strings
str1 = "Hello"
str2 = "World"  
final_str = str1 + str2
print(final_str)  # Output: HelloWorld
# length of strings
print(len(final_str))  # Output: 11
print(len(str1))  # Output: 5
print(len(str2))  # Output: 6  

final_str = str1 + " "+ str2
print(final_str)  
print(len(final_str))

# indexing

str1 = "Nisha Yadav"
ch = str1[3]+str1[0]
print(ch)

# slicing
str = "nisha_College"
print(str[1:5]) # Output: isha
print(str[1:5]+str[6:9]) 
print(str[5:len(str)])
print(str[:5])
print(str[5:])

# slicing with negative index
str = "Nisha_Yadav"
print(str[-10:-4])    