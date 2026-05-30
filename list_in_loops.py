# Print the elements of the following list using a loop: 
# [1, 4, 9, 16, 25,36,49,64,81,100] and
# search for a number x in this tuple using loop: 
# (1, 4, 9, 16, 25,36,49,64,81,100)

nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

index = 0
while index < len(nums):
    print(index, nums[index])
    index += 1

numb = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 49)

x = 49
idx = 0
while idx < len(numb):
    if(numb[idx] == x):
        print("Found at index", idx)
    else: 
        print("Finding...")
    idx += 1