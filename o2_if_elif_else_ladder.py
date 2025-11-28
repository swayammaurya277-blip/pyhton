age=int(input("enter your age"))
if(age>=18):
    print("your age above age of consent")

elif(age<0):
    print("your age is invalid")


elif(age==0):
    print("your age is invalid")
else:
    print("your age below age of consent")


print("end of program")