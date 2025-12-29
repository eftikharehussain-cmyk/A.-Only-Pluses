# A.-Only-Pluses
t=int(input())
for _ in range(t):
    a,b,c = map(int,input().split())
    for i in range(5):
        _min = min(a,b,c)
        if a == _min:
            a += 1
        elif b == _min:
            b += 1
        elif c == _min:
            c += 1
    print(a * b * c)
