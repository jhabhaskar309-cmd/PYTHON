for i in range(100):   
    if(i == 34):      #prints till 33  
        break         #exit the loop right now
    print(i)

for i in range(100):
    if(i == 34):      #prints till 99, obviously skipping 34.
        continue      #skip the iteration(skip's 34)
    print(i)


for i in range(4):
    print("printing")     #will print painting after every iteration
    if(i == 2):
        continue
    print(i)