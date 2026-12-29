yyyy, mm, dd = map(int, input().split('.'))

if 1<=yyyy<=2021 and 1<=mm<=12 and 1<=dd<=28:
    print(f"{mm}-{dd}-{yyyy}")
else:
    print("error")