s=input()
v=set()
for i in s.lower():
    if i in "aeiou":
        v.add(i)
print(v)
print(len(v))
