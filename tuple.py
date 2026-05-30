tup = (6, 8, 5, 9, 7)
print(tup)
print(tup[2])
print(tup[1])

tup = ()
print(tup)
print(type(tup))

tup = (1)
print(tup)
print(type(tup))   # inter rype

tup = (0.8)
print(tup)
print(type(tup))   # float type

tup = ("hiiii") 
print(tup)
print(type(tup))   # string type    

tup1 = (1,)
tup2 = (0.8,)
tup3 = ("hiiii",)
print(tup1, tup2, tup3)
print(type(tup1), type(tup2), type(tup3))   # tuple type

# slicing in tuple

tup = (6, 8, 5, 9, 7)
print(tup[3:4])

# returns index of first occurence
# it finds in which index the elemnet is..
tup = (6, 8, 5, 9, 7)
print(tup.index(9))

# counts total ocuurence of the element
tup = (6, 8, 5, 9, 7, 6, 9, 5, 9, 6, 7)
print(tup.count(9))