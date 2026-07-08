name=input("Enter your name=")
qulification=input("Enter your qulification=")
roll_no=int(input("Enter your roll no:"))
AI=int(input("Enter your artificial intelligence marks:"))
cn=int(input("Enter your computer network marks:"))
web=int(input("Enter your web programing2 marks:"))
DAA=int(input("Enter your design analysis of algorithm:"))
rdbms=int(input("Enter your mark:"))
dt=int(input("Enter your mark:"))
total=550
add= AI+cn+web+DAA+rdbms+dt
per=add/total*100
print(name)
print(qulification)
print(roll_no)
print(AI,cn,web,DAA,rdbms,dt,sep=",")
print("total:",total)
print("add:",add)
print("your percentage is:",per)