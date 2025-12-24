import random
quiz={
"q1":{"q":"Capital of Nepal?","o":{"A":"Pokhara","B":"Kathmandu","C":"Biratnagar","D":"Lalitpur"},"a":"B"},
"q2":{"q":"2+2=?","o":{"A":"3","B":"4","C":"5","D":"6"},"a":"B"},
"q3":{"q":"Python is?","o":{"A":"Snake","B":"Language","C":"Game","D":"OS"},"a":"B"}
}
keys=list(quiz.keys())
random.shuffle(keys)
score=0
for k in keys:
    print(quiz[k]["q"])
    for o in quiz[k]["o"]:
        print(o,quiz[k]["o"][o])
    ans=input().upper()
    if ans==quiz[k]["a"]:
        score+=1
print(score)