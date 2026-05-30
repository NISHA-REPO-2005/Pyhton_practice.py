# EX- range(5)
# initial = 0, step size = 1, end = 5
sequence = range(10)
"""print(sequence[0])
print(sequence[2])
print(sequence[1])
print(sequence[3])"""

# LOOPs

'''for i in sequence:
    print(i)'''

# OR

'''for i in range(10): # range(stop)
    print(i)'''

'''for i in range(2, 10): # range(strat, stop)
    print(i)'''
'''
for i in range(2, 10, 2): # range(start, stop, step)
    print(i)
'''

# 1 to 100 print all even and all odd numbers using range.
for i in range(1, 101, 2):
    print(i)
print("\t")
for i in range(2, 101, 2):
    print(i)