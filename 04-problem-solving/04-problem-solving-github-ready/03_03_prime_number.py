n=int(input("Enter a number: "))
flag=0

if n<2:
    flag=1
else:
    for i in range(2,n):
        if n%i==0:
            flag=1
            break

if flag==0:
    print("Prime Number")
else:
    print("Not Prime Number")
print("This code executed by MD MUNNA MIA")
