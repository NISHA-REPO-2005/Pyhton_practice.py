'''def calc_sum(a, b):
    sum = a + b
    print(sum)
    return sum

calc_sum(5, 17)
a = 5
b = 17
sum = a+b
print(sum)

calc_sum(9, 12)'''

# Function definition
'''def calc_sum(a, b): #parameters 
    return a + b

sum = calc_sum(178, 25) # function call; arguments
print(sum) '''

'''def print_Hello(): # no parameter and no return value
    print("Hello")

print_Hello()
print_Hello()
print_Hello()
'''
'''def print_Hello(): # None
    print("Hello")

output = print_Hello()
print(output)'''

# Average of three numbers

'''def calc_avg(a, b, c):
    sum = a + b + c
    avg = sum / 3
    print(avg) # OR
    return avg

calc_avg(5, 2, 7)'''

'''print("College", "kudghat") # sep = " " / sep -> seperator
print("Nisha")''' # end = "\n"
# indentation and sperator automatically comes into print

# if we want  to  print both the outputs in the same line then...,
'''print("Nisha", end=" ") # OR
print("Nisha", end="@")
print("Yadav")'''

# Default Assignment

def cal_values(a=2, b=5):
    print(a * b)
    return a * b
cal_values()

# OR
def cal_values(a, b=5):
    print(a * b)
    return a * b
cal_values(2) # the value of a automatically will ome as a = 2

