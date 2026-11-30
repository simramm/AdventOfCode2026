with open(__file__[-5:-3]+'.in') as f: data = f.read()
#with open(__file__[-5:-3]+'-test.in') as f: data = f.read()

lines = data.split("\n")



lines = [x.split() for x in data.split("\n")]


#lines = data.split()
#lines = list(map(int, data.split('\n')))
#lines = list(map(int, data.split(',')))
#lines = [x.split("\n") for x in data.split("\n\n")]