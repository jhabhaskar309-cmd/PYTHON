# can you change the values inside a list which is contained in a set S?

s = {8, 7, 12, "bhaskar", [1,2]}
s[4][0] = 9
print(s)         #return's an error because: 1.sets do not support indexing and 
                 #                           2.list cannot be stored under set.