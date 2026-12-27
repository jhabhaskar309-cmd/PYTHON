#invert the pyramid of problem 42.

'''
for n = 3

*****
 ***
  *

'''

n = int(input("enter a number: "))
for i in range(n,0,-1):
    print(" " * (n-i), end="")
    print("*" * (2*i-1))
    