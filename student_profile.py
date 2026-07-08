n=input("Enter your name:")
ag=int(input("Enter your age:"))

h=[]
for i in range(3):
    hobby=input("Enter your hobbies:")
    h.append(hobby)

student_profile={
    'name':n,
    'age':ag,
    'address':" kolhapur",
    'std':"bca 3rd",
    'hobbies':h,
    'prn':(123456789)
}
print(student_profile['name'],student_profile['age'],student_profile['std'],student_profile['hobbies'],student_profile['prn'],student_profile['address'],)