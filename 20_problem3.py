# Write a Python program to generate multiplication tables from 2 to 20 and write each table into a separate file. 
# Place all these files inside a folder named tables.

def generatetable(n):
    table = ""
    for i in range(1, 11):
        table += f"{n} x {i} = {n*i}\n"

    with open(f"tables/tables_{n}.txt", "w") as f:
        f.write(table)

for i in range(2, 21):
        generatetable(i)