fruits=['apple','mango','strwaberry']
f1=tuple(fruits)#covert list to tuple
print(f1)#print tuple

f2=list(f1)#again convert tuple into list
f3=f2.pop(3)#removed last item
li=tuple(f3)
print(li)