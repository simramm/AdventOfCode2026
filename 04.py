import itertools
with open(__file__[-5:-3]+'.in') as f: data = f.read()
lines = data.split("\n")

def check(barcode,line):
    while len(barcode)<len(line):
        barcode+=barcode
    for i in range(len(line)):
        if line[i] == '?':
            continue
        elif line[i] != barcode[i]:
            return False        
    return True

def calculate(line):    
    chars = set(line)
    if '?' in chars:
        chars.remove('?')
    if len(chars) == 0 or len(chars) == 1:
        return 1    
    for x in range(len(chars),len(line)+1):        
        barcodes = list(itertools.product(chars,repeat=x))        
        for bc in barcodes:
            if check(''.join(bc),line):
                return len(''.join(bc))
            
print(sum(calculate(x) for x in lines))