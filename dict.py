

# print(type(a))
# print(a[102])

na={}
e=int(input("give the number of student"))
i=1
while i<=e:
    name=input("student name")
    marks=int(input("marks of student"))
    na[name]=marks
    i=i+1
print("namr of student","\t","marks")
for x in na:
    print("\t",x,"\t\t",na[x])
    