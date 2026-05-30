#print("Hello Nisha")
name = "nisha"
age = 20
price = 19.99
#print("Hello " + name)
#print("You are " + str(age) + " years old")
#print("The price is $" + str(price))

print(type(name))
print(type(age))
print(type(price))

name1 = "Nisha"
name2 ='Nisha'
name3 = """Nisha"""
name4 = '''Nisha'''  

print(name1)
print(name2)
print(name3)
print(name4)

age = 20
old = False
a = None
print(type(age))
print(type(old))    
print(type(a))

a = 5000
b = 600
diff = a - b
print(diff)

# Logical operators
x = 10
y = 5
print(not False)  # True
print(not True)   # False
print(not (x > y))  # True
print(not (x < y))  # False
# In and operator both values must be true for the result to be true if one value is false then the result will be false.
print(x > y and y > 0)  # True
print(x > y and y < 0)  # False

#In or operator only one value must be true for the result to be true if both values are false then the result will be false.
print(x > y or y < 0)  # True
print(x < y or y < 0)  # False

# Type conversion
num1 = 25
num2 = 3.14
sum = num1 + num2
print(sum)  # Output: 28.14

name = input("Enter your name: ")
age = int(input("Enter your age: "))
marks = float(input("Enter your marks: "))
print("Welcome", name)
print("Your age is", age)
print("Your marks are", marks)