f = open("20_file3.txt" , "r")            #r - open for reading
lines = f.readlines()                     #w-> open for writing
print(lines, type(lines))                 #a-> open for appending
f.close()                                 #+-> open for updating

            #OR

f = open("20_file3.txt" , "r")

line1 = f.readline()
print(line1, type(line1))

line2 = f.readline()
print(line2, type(line2))

line3 = f.readline()
print(line3, type(line3)) 

line4 = f.readline()
print(line4, type(line4))
        
f.close()