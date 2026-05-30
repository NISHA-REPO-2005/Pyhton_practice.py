# Write a program to enter marks of 3 subjects from the user and store them in a dictionary.
# Start with an empty dictionary and add one by one. 
# Use subject name as key and marks as value.

marks = {}

value = int(input("Enter phy: "))
marks.update({"phy" : value})

value = int(input("Enter chem: "))
marks.update({"chem" : value})  

value = int(input("Enter math: "))
marks.update({"math" : value})

print(marks)