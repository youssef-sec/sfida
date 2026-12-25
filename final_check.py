from Crypto.Util.number import long_to_bytes
from math import gcd, isqrt
from fpylll import IntegerMatrix, LLL
import itertools

env = {}
exec(open('output.txt').read(), env)
n, c, hints = env['n'], env['c'], env['hints']
e = 65537
H = hints

M = IntegerMatrix(4, 4)
M[0,0], M[0,1], M[0,2], M[0,3] = H[0], H[1], H[2], 0
M[1,0], M[1,3] = n, 1
M[2,1], M[2,3] = n, 1
M[3,2], M[3,3] = n, 1
LLL.reduction(M)
R = [[int(M[i,j]) for j in range(4)] for i in range(4)]

q = None; kvec = None
for combo in itertools.product(range(-3,4), repeat=4):
    s = [sum(combo[i]*R[i][j] for i in range(4)) for j in range(4)]
    S = s[0]*H[0]+s[1]*H[1]+s[2]*H[2]
    g = gcd(abs(S), n) if S else 0
    if 1 < g < n:
        q = g; kvec = s[:3]; break

p = n // q
print("q =", q)
print("p =", p)
print("check p*q == n :", p*q == n)
phi = (p-1)*(q-1)
d = pow(e, -1, phi)
m = pow(c, d, n)
flag = long_to_bytes(m)
print("flag =", flag.decode())
fv = int.from_bytes(flag, "big")
print("pow(int.from_bytes(flag, \"big\"), 65537, n) == c ->", pow(fv, 65537, n) == c)
