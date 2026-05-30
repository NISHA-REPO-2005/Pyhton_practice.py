"""w -> write and a -> append (at the end)"""

"""f = open("C:/Users/USER/OneDrive/Desktop/python.py/file.txt", "w")
f = open("C:/Users/USER/OneDrive/Desktop/python.py/file.txt", "a")
f.write("I'm reading Python\nAnd after this I'll learn java")
f.close()"""

"""f = open("file.txt", "w") # the file automatically be opened if it exists
f = open("file.txt", "a") # the file automatically be opened if it exists
f.close()"""

# OVERWRITE
"""f = open("C:/Users/USER/OneDrive/Desktop/python.py/file.txt", "r+")
f.write("ABC._")
print(f.read())
f.close()"""

# Reading and writing
f = open("C:/Users/USER/OneDrive/Desktop/python.py/file.txt", "w+")
#f.write("ABC._")
print(f.read())
f.write("abc")
f.close()

# APPEND

f = open("C:/Users/USER/OneDrive/Desktop/python.py/file.txt", "a+")
print(f.read())
f.write("abc")
f.close() 

"""r+ -> read + overwrite (ptr start) -> no truncate
w+ -> read + overwrite -> truncate
a+ -> read + append (ptr end) -> no truncate"""