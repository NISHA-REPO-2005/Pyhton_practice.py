# Write a program to find n numbers. (using while)

n = int(input("Enter a value: "))

sum = 0
'''for i in range(1, n+1):
    sum += i

print("Total sum is: ", sum)'''

i = 1

while i <= n:
    sum += i
    i += 1

print("Total sum = ", sum)