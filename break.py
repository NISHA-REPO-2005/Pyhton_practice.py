numb = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 49)

x = 49
idx = 0
while idx < len(numb):
    if(numb[idx] == x):
        print("Found at index", idx)
        break
    else: 
        print("Finding...")
    idx += 1
print("End of loop")