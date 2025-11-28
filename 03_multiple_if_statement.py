age=int(input("enter your age"))
#if statement 1
if(age%2==0):
    print("nmber is even")
    #if statement 2
if(age>=18):
    print("your age is above age of consent")

elif(age<0):
    print("youe age is invalid")


elif(age==0):
    print("youe age is invalid")
else:
    print("your age below age of consent")


print("end of program")