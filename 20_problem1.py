#write a program to read the text from a given file '20_poems.txt' and find out whether it contains the word 'twinkle'.

f = open("20_poems.txt", "r")
data = f.read()
if ("twinkle" in data):
    print("twinkle is present in the poem")
else:
    print("twinkle is not present in the poem")
f.close()