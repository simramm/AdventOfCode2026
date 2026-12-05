import math
with open(__file__[-5:-3]+'.in') as f: data = f.read()
buttons = [x.replace("[","").replace("]","") for x in data.split(" ")]

def next_presses(num):
    prev_num = num    
    num_list = set()
    for x in buttons: # incl. test cases to obfuscate input
        num = prev_num
        if x == '1->9':            
            num = int(str(num).replace('1','9'))            
        elif x == 'oct':            
            num = int(str(oct(num)[2:]))
        elif x == '*9':            
            num = num*9        
        elif x == '3':            
            num = num*10+3        
        elif x == '0->9':            
            num = int(str(num).replace('0','9'))            
        elif x == 'bksp':            
            num = math.floor(num / 10)            
        elif x == '/2':            
            num = math.floor(num / 2)        
        elif x == '*8':            
            num = num * 8            
        elif x == '7':            
            num = num*10+7
        elif x == '9':            
            num = num*10+9        
        if num <10000:
            num_list.add(num)        
    return num_list

nums = set([0])
i = 0
growing = True
while growing:
    prev = len(nums)    
    for k in list(nums):
        for j in next_presses(k):            
            nums.add(j)        
    i+=1
    if i == 3: print('3 presses:',sum(nums))
    post = len(nums)
    if prev == post: growing = False
print(i,'presses:',sum(nums))