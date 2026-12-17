n=[5,2,4,1,8,0]
def razd(n):
    if len(n)<=1:
        return [n]
    mid = len(n)//2
    part1 = n[:mid]
    part2 = n[mid:]
    d = razd(part1) + razd(part2)
    return d

print(razd(n))


def sliyanie(n):
    while len(n)>1:
        a = n.pop(0)
        b = n.pop(0)
        
        temp = []
        while len(a) > 0 and len(b) >0:
            if a[0] <b[0]:
                temp.append(a.pop(0))
            else:
                temp.append(b.pop(0))
                
        temp = temp + a + b
        n.append(temp)
    if len(n) == 1:
        d = n[0]
        
    return d

print(sliyanie(razd(n)))
   
