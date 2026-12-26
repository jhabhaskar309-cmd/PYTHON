#write a program to print multiplication table of a given number using for loop.

n = int(input("enter a number: "))

for i in range (1, 11):
    print(f"{n} x {i} = {n*i}")   #In Python, f stands for Formatted String Literal, commonly called an f-string.
                            #It allows you to insert variables and expressions directly inside a string using {}.
       
    # print(n, "x", i, "=", n*i)