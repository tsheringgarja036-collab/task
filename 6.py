s=input()
w=s.split()
d={}
for i in w:
    i=i.lower()
    d[i]=d.get(i,0)+1
for k in sorted(d):
    print(k+":",d[k])