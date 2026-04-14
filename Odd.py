a = [12, 22, 32, 42, 52, 62]
b=[]

for i in range(len(a)):
      if i % 2 != 0:
            b.append(a[i])

print(b)