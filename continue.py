i = 0
while i <= 5:
    if(i == 3):
        i += 1
        continue # acts as skip and after this all the steps will be skipped
    print(i)
    i += 1
print("\n")

# Printing the odd numbers
i = 1
while i <= 10:
    if(i % 2 == 0):
        i += 1
        continue
    print(i)
    i += 1