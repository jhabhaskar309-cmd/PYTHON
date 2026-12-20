# program to detect double space in a string

name = "bhaskar is a good boy"
print(name.find("  "))        #if there is no double space in string it'll return -1



name = "bhaskar is a good  boy"
print(name.find("  "))         #if there is a double space in the string,
                               #it'll return the index at which the double space is