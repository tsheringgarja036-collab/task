s=input()
w=s.split()
u=set()
for i in w:
    u.add(i.lower())
print(len(w))
print(len(u))