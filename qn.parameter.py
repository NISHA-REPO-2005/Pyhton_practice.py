# Write a function to print the elements of a list in a single line. (list I the parameter)

cities = ["delhi", "gurgaon", "naoida", "pune", "chennai", "mumbai"]
heroes = ["Thor", "Ironman", "Captain_America"]

def print_list(list):
    for item in list:
        print(item, end= " ")

print_list(heroes)