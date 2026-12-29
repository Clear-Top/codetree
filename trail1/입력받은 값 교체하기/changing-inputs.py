a, b = map(int, input().split())

if 1<=a<=100 and 1<=b<=100:
    a, b = b, a
    print(a, b)
else:
    print("error")