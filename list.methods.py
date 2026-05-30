"""
sort() method is used to sort the list in ascending order by default. It can also be used to sort the list in descending order by passing the reverse parameter as True.
list = [1,2,6,4,3]
list.append(6)
print(list)
print(list.sort())
print(list)
print(list.sort(reverse=True))
print(list)
"""
"""
list = ["litchi", "banana", "apple", "grape"]
list.sort()
print(list)
list.sort(reverse=True)
print(list)
list.append("orange")
print(list)
"""
"""
# reverses list
list = ['a', 'k', 'u', 'y', 'e']
list.reverse()
print(list)
"""
'''
# insert element at insert

list = [2, 1, 3, 6]
list.insert(3,9)
print(list)

list = ["Nisha", "Radha", "Riya", "Siya"]
list.insert(4, "priya")
print(list)
'''
# remove element from list

list = [0, 1, 2, 3, 4, 5]
list.remove(3)
print(list)

# remove element from list using pop....pop removes element at specified index
list = [0, 1, 2, 3, 4, 5]
list.pop(2)
print(list)


