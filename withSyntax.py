# with automatically closes the file so we not have to write  f.close()

with open("C:/Users/USER/OneDrive/Desktop/python.py/file.txt", "r") as f:
    data = f.read()
    print(data)