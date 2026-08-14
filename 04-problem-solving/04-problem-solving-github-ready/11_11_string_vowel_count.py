text=input("Enter a string: ")
count=0

for ch in text:
    if ch in "aeiouAEIOU":
        count=count+1

print("Vowel =",count)
print("This code executed by MD MUNNA MIA")
