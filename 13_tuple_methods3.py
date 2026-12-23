#4. length: use the 'len()' function to get the length of a tuple
my_tuple = (1,2,3,4)
print(len(my_tuple))       #output: 4


#5. Min and Max: use the 'min()' and 'max()' functions to get the smallest and largest elements in a tuple.
my_tuple = (3,1,4,2)
print(min(my_tuple))      #output: 1
print(max(my_tuple))      #output: 4


#6. Slicing: Tuples support slicing to creat a new tuple from a subset of the original.
my_tuple = (1,2,3,4,5)
sliced = my_tuple[1:4]
print(sliced)             #output: (2,3,4)


#7. unpacking: tuples can be unpacked into the individual variables.
my_tuple = (1,2,3)
a,b,c = my_tuple
print(a,b,c)              #output: 1 2 3 