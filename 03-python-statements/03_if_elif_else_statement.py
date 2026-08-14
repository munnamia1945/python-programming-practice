"""
if..else if....else if ....else
Syntext:
if condition:
    statement
elif:
    statement
elif:
    statement
    ..
    ..
    ..
    ..
else:
    statement

"""

mark = int(input("Enter Your Mark: "))

if mark >100:
    print("Your input is invalid")
elif mark >= 80:
    print("Your Grade id A+")
elif mark >= 70:
    print("Your Grade id A")
elif mark >= 60:
    print("Your Grade id A-")
elif mark >= 50:
    print("Your Grade id B+")
elif mark >= 55:
    print("Your Grade id B")
elif mark >= 50:
    print("Your Grade id B-")
elif mark >= 45:
    print("Your Grade id C")
elif mark >= 40:
    print("Your Grade id D")
elif mark <0:
    print("You Enter Negative Value")

else:
    print("Your Grade id F")
print("This code executed by MD MUNNA MIA")
