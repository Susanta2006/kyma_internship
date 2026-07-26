student={
    "name":"John",
    "age":15
}
student["Salary"]=2500000
print(student)
del student["name"]

for key,value in student.keys(),student.values():
    print(key,value)