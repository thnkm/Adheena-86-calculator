a=int(input("enter the mark of maths"))
b=int(input("enter the mark of english"))
c=int(input("enter the mark of physics"))
Total=a+b+c
print("Total mark",Total)
avg=Total//3 
print("averge is",avg)
if avg>=80:
  print("gradeA")
elif avg<80 and avg>60:
  print("grade B")
else:
  print("grade C")
