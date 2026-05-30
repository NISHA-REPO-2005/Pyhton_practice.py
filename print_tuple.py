# Search for a number x in this tuple using: 
# (1, 4, 9, 16, 25, 36, 49, 64, 81, 100) -> linear search

numb = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 9, 36, 49, 64)

x = 36

idx = 0
for el in numb : 
    if(el == x):
        print("Number found at index: ", idx)
    idx += 1