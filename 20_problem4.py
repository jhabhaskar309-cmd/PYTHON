with open("20_problem4.txt", "r") as f:
    content = f.read()

content = content.replace("donkey", "####")         #- replace() is a string method.
                                                    #- It replaces every occurrence of "Donkey" with "#####".

with open("20_problem4.txt", "w") as f:
    f.write(content)