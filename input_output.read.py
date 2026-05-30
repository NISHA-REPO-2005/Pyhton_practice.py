# Open, Read/Write and Close files
f = open("C:/Users/USER/OneDrive/Desktop/python.py/file.txt", "rt")
# we can also simply write t or r because t is the text mode(default)
#data = f.read() "it'll return all the data present in the file"
#data = f.read(7) "Here 7 defined only first 7 letters I want to read from the file"
#print(data)
#print(type(data))
line1 = f.readline()
# line1 is that only the first line will be printed from the file and "\n" <-also at the end
print(line1)

line2 = f.readline()
# line2 is that only the 2nd line will be printed from the file
print(line2)


f.close

'''r -> reading
w -> writing
x -> create a new file amd open it for writing
a -> append (means to add something at the end)
b -> binary mode
t -> text mode
+ -> read and write
r+ -> read and write
w+ -> read and write
data = f.readline() -> reads one line at a time
data = f.read() -> reads the entire file

once the data is read all the functions after that like line1, line2 will give empty space / lines.
'''

