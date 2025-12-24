d={}
s=set()
n=int(input())
for i in range(n):
    c=int(input())
    if c==1:
        w=input()
        m=input()
        if w in s:
            print("Word already exists.")
        else:
            d[w]=m
            s.add(w)
    elif c==2:
        for w in sorted(d):
            print("Word:",w,"Meaning:",d[w])
    elif c==3:
        w=input()
        if w in d:
            del d[w]
            s.remove(w)
        else:
            print("Word not found.")
    elif c==4:
        print("Exit")
        break
print(s)