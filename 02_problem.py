sub1=int(input("enter marks: "))
sub2=int(input("enter marks: "))
sub3=int(input("enter marks: "))
# Check for total percentage
total_percenage=((sub1+sub2+sub3)/300)*100

if(total_percenage>=40 and sub1>=33 and sub2>=33 and sub3>=33):
    print("you are pass")
else:
    print("you are fail")
