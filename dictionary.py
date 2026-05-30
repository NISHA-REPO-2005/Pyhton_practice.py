# key : values
 
student = {
    "name" : "John",
    "age" : 20, 
    "grade" : "A",
    "subjects" : ["Math", "Science", "English"]
}

null_dict = {}
print(null_dict)
null_dict["name"] = "Jane"
print(null_dict)
'''
print(student)
student["age"] = 21
student["grade"] = "A+"
student["surname"] = "Doe"
print(student)
print(type(student))'''

# nested dictionary

student = {
    "name" : "John",
    "subjects" : {
        "math" : 85,
        "science" : 90,
        "english" : 88,
    }

}

# print(student["subjects"]["science"])

print(len(list(student.keys()))) # returns all keys

print(student.values())# returns all values
print(list(student.values())) # returns all values as a list

print(student.items()) # returns all (key, value) pairs as tuples in a list  
print(list(student.items())) # returns all key-value pairs as tuples in a list
print(list(student.items())[1]) # returns the second key-value pair as a tuple

print(student["name"]) # returns the value associated with the key "name"
# print(student["name2"]) # raises a KeyError since "name2" does not exist in the dictionary
# print(student.get("name2")) # returns None since "name2" does not exist in the dictionary
'''
here the program will givve error if the key name is wrong and the code after that line will also not be printed but if we use .get then none will show and after that also all the codes will be printed.
'''
print(student.get("name"))



student.update({"city" : "New York"}) # adds a new key-value pair to the dictionary or updates the value of an existing key if it already exists
print(student)

# OR

new_value = {"city" : "New York"}
student.update(new_value)
print(student)