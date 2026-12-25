ans = []
for n in range(1, 10000):
    r = bin(n)[2:]
    if n % 3 == 0:
        n = str(n) + r[-3:]
    else:
        n = r + bin((n % 3) * 3)[2:]
    r = int(r, 2)
    if r <= 130:
        ans.append(n)
print(max(ans))
