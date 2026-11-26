l=list(map(int,input().split()))
if len(l)%2!=0:
    print("enter even number of integer.")
else:
    l.sort()
    size=len(l)//2
    small=l[:size]
    large=l[size:]
    print("small: ",small)
    print("large: ",large)
