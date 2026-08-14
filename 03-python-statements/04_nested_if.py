age = int(input("Enter your age: "))
has_ID = int(input("Enter your has_ID /1: "))

if age >= 18:
    if has_ID == 1:
        print("You Can Enter")
    else:
        print("Need ID")
else:
    print("You are Under Age")
print("This code executed by MD MUNNA MIA")
