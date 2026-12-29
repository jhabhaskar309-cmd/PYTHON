#write a python function to print first n lines of the following pattern:
'''
***
**
*
'''

def pattern(n):
    if(n == 0):         #base condition->It tells Python to stop recursion when n becomes 0.
        return("")        #Without this condition, the function would keep calling itself.
    print("*" * n)
    pattern(n-1)      #recursive call->It calls the same function again, but decreases the value of n by 1.

pattern(3)