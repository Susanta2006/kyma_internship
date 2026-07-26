file=open("log.txt","a")
file.write("New Entry\n")
file.close()

file=open("log.txt", "r")
print(file.read())
file.close()

file=open("test.txt", "r")
print(file.read())
file.close()