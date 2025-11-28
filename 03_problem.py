p1="Make a lot of money"
p2="buy now"
p3="subscribe this"
p4="click this"


#USE OF IN KEY WORD!

message=input("enter your message: ")
if(p1 in message or p2 in message or p4 in message or p4 in message):
    print("this message is spam")
else:
    print("this message is not a spam")