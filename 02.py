with open(__file__[-5:-3]+'.in') as f: data = f.read()
num,counter,distance = 1,1,0
for w in data:
    if w == "r":
        num = 1
    elif w == 'o':
        num = 2
    elif w == 'y':
        num = 3
    elif w == 'g':
        num = 4
    elif w == 'b':
        num = 5
    elif w == 'v':
        num = 6
    if counter >= num:
        distance += (6-(counter-num))
    elif counter < num:
        distance += num-counter
    counter = num
print(distance)
print((len(data)-1)*6-5)