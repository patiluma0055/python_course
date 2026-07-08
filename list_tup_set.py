li1=[10,40,5,42]
li=tuple(li1)#covert list into tuple
print("List converted into tuple:",li)#print tuple

l1=list(li)#again convert tuple into list
l1.pop(2)#removed last item
tup=tuple(l1)
print("Removed last item:",tup)

s=set(tup)#convert tuple into set
print("Tuple converted into set:",s)

li2=[25,42,5]
se=set(li2)
print("List converted into set:",se)

#operations on set
print("Operations on set")
a=s|se #union set
print("Union:",a)

b=s&se #intersection set
print("Intersection:",b)

c=s-se #difference set
print("Difference:",c)

d=s^se #symmetric set
print("Symmetric:",d)