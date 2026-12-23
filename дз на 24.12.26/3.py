ans = []
for n in range(1, 1000):
    r = bin(n)[2:]
    if n % 2 == 0:
        r = '1' + r + '1'
    else:
        r = '1' + r + '00'
    r = int(r, 2)
    if n <= 113:
        ans.append(r)

print(max(ans))
