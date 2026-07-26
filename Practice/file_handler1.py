#Appending data to an existing file

with open("test.txt", "a") as f:
    f.write("Hello World\n")
    f.write("Teacher is Kartik\nStudent is Susanta\n")
    
#with open("test.txt", "w") as f:
    f.write("Teacher is Rajat\n") 
    
with open("test.txt", "r") as f:
    print(f.read())