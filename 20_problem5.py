words = ["Donkey", "stupid", "idiot"]

with open("20_problem5.txt", "r") as f:
    content = f.read()

for word in words:
    content = content.replace(word, '&' * len(word))

with open("20_problem5.txt", "w") as f:
    f.write(content)