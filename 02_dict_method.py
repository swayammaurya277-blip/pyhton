marks={
    "Harry": 100,
    "Shubham": 50,
    "Rohan": 20
}

print(marks.keys())
print(marks.values())

marks.update({"Harry":99,"Renuka":100})
print(marks)

print(marks.get("Harry2"))#print none
print(marks["Harry2"])#print error