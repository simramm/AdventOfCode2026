with open(__file__[-5:-3]+'.in') as f: data = f.read()
lines = data.split("\n")
def solve(p):
    rot_squares=0
    for l,line in enumerate(lines):
        for c,x in enumerate(line):
            if lines[l][c] == '#':
                r = 1
                while r<len(line)-c:
                    u = 0
                    while u<len(lines)-l and l+r+u < len(lines) and c>=u:
                        if lines[l+u][c+r] == '#' and lines[l+r][c-u] == '#' and lines[l+r+u][c+r-u] == '#':
                            rot_squares+=1
                        if p==2:
                            u+=1 #rotate
                        else:
                            break
                    r+=1
    return rot_squares
print(solve(1))
print(solve(2))