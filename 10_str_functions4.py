# 5  string.find(word) - The find() function searches for a word or character in a string 
#                        and returns the index (position) of its first occurrence.

name = "bhaskar"
print(name.find("a"))
print(name.find("kar"))
print(name.find("z"))

# name.find("a") - Returns 2 because the first a is at index 2.
# name.find("kar") - Returns 4 because "kar" starts at index 4.
# name.find("z") - Returns -1 because z is not present.