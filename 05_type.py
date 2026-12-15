# type() function is used to find the data type of given variable in python

a=1
t=type(a)  #class<int>
print(t)


a = 11.11
t = type(a)
print(t)

a = "bhaskar"
t = type(a)
print(t)

a = "43.65"    #it is a string
t = type(a)
print(t)

a = "43.65" 
b = float(a)    # a but the type should be float
t = type(b)
print(t)