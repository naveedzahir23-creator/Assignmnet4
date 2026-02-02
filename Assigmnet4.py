word ="I am coding right now"
d1={chr(i):0 for i in range(97,123)}
for i in word:
    if(i!=" "):
     d1[i.lower()]+=1
print(d1)

