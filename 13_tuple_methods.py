A = (2,3,4,False,"bhaskar",2,2,3,2)
print(A)
no = A.count(2)             #returns the number of times a specified value appears in the tuple.
print(no)

my_tuple = (1,2,3,2,4,2)
count_2 = my_tuple.count(2)
print(count_2)

i = A.index(2)             #index()-returns the index of the first occurence of a specified value in the tuple.
print(i)                           #Raises a 'ValueError' if the value is not found.
i = A.index(3)
print(i)

i=A.index("bhaskar")
print(i)