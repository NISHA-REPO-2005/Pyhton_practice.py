# The repeated elemnts will be ignored. Set is unordered.
collection = {"apple", "banana", "cherry", "cherry", 1, 2, 2, 3, 4, 5, 4}
print(collection)   
print(type(collection))
print(len(collection)) # duplicate items ignored.

#collection = {} # Empty  dictionary
#print(type(collection))

collection = set() # Empty set
print(type(collection))

# METHODS IN SET
collection = {"apple", "banana", "cherry", 1, 2, 3, 4, 5}
collection.add("orange")
print(collection) # adds element to set

collection = {"apple", "banana", "cherry", 1, 2, 3, 4, 5}
collection.remove("banana")
print(collection) # removes element from set

collection = {"apple", "banana", "cherry", 1, 2, 3, 4, 5}
collection.discard("banana")
print(collection) # discards element from set (no error if element not found)

collection = {"apple", "banana", "cherry", 1, 2, 3, 4, 5}
collection.clear()
print(collection) # clears all elements from set

collection = {"apple", "banana", "cherry", 1, 2, 3, 4, 5}
print(collection.pop()) # removes and returns an arbitrary element from the set.
print(collection.pop()) # remmoves elements randomly
print(collection.pop())
print(collection.pop())
print(collection.pop())


# set1.union(set2) (Combines both set values and returns new set)
seta = {"nisha", "abhishek", "ayush"}
setb = {1,2,3,4,5}
union_set = seta.union(setb)
print(union_set)

# set1.intersection(set2) combines the values and returns the common set values...
set1 = {1, 2, 3, 4, 6}
set2 = {5, 8, 7, 1, 2}
print(set1.intersection(set2))