str = "i am a student..."
print(str.endswith("..")) # returns True if the string ends with substr

# capitalize the first letter of the string
print(str.capitalize())
print(str)  # the original string is not changed

# replace a substring with another string
str = "My name is Nisha..."
print(str.replace("Nisha", "akansha"))

#  returns the 1st index  of 1st occurrence of a substring
str = "My name is Nisha..."
print(str.find("N"))

# counts the occurrence of a substring in the string
str = "My name is Nisha..."
print(str.count("s"))