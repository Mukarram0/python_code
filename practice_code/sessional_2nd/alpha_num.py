text=input("enter a string:  ")
alpha=[]
num=[]

for ch in text:
    if ch.isalpha():
        alpha.append(ch)
    elif ch.isdigit():
        num.append(ch)

print("alphabets: ",alpha)
print("numbers: ",num)
