#write a program to greet all the person names stored in list 'l' and which start with s.

l = ["bhaskar","suchi","shristi","sona"]

for name in l:
    if(name.startswith("s")):
        print(f"hello {name}")
