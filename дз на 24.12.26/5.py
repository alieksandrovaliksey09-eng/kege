ans = []
c = 0
for n in range(1, 1000):
    r = bin(n)[2:]
    while r != 0:
        a = r % 10
        c = c + a
        r = r // 10
    r = bin(n)[2:]
    if c % 2 == 0:
        r = r + '0'
        r = '10' + r[2:]
    else:
        r = r + '1'
        r = '11' + r[2:]
    r = int(r, 2)
    if n >= 16:
        ans.append(r)
print(ans)
    
    
