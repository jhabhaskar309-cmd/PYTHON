#write a program to mine a log file and find out whether it contains 'python'.

with open("20_log.txt", "r") as f:
    content = f.read()

if("python" in content):
    print("yes python is there")

else:
    print("no python is not there")