#It is the best way to open and close the file automatically is the with statement.

f = open("20_file.txt", "r")
print(f.read())
f.close()

#the same can be written using with statement like this:

with open("20_file.txt", "r") as f:
    print(f.read())