with open(__file__[-5:-3]+'.in') as f: data = f.read()
ids = list(map(int, data.split("\n")))
dict1 = {}
for id in ids:
    if id not in dict1:
        dict1[id] = 1
    else:
        dict1[id] += 1
reslist=list(sorted(dict1.items(), reverse=True, key=lambda item: item[1]))
print(reslist[0][0]*reslist[1][0]*reslist[2][0])
print(reslist[-1][0]*reslist[-2][0]*reslist[-3][0])