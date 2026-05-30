# Write a program to check if a list contains a palindrome of elements. (Hint: use copy() method).

list1 = ["m", "a", "d", "a", "m"]

list1_copy = list1.copy()
list1_copy.reverse()

if(list1_copy == list1):
    print("The list is a palindrome.")
else:
    print("The list is not a palindrome.")
