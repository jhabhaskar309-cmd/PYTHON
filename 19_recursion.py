#When a function calls itslef it is known as recursion.
'''
factorial(0) = 1
factorial(1) = 1
factorial(2) = 1 x 2
factorial(3) = 1 x 2 x 3
factorial(4) = 1 x 2 x 3 x 4

factorial(n) = n x (n-1) x .... x 3 x 2 x 1

factorial(n) = n * factorial(n-1)

'''
def factorial(n):
    if(n == 0 or n == 1):
        return 1
    return n * (n-1)

n = int(input("enter a number: "))
print(f"the factorial of this number is: {factorial(n)}")
