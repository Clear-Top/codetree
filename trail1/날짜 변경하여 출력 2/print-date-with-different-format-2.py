# 입력값의 1시간뒤

mm, dd, yyyy = map(int, input().split('-'))

if 1<=yyyy<=2021 and 1<=mm<=12 and 1<=dd<=28:
    print(f"{yyyy}.{mm}.{dd}")
else:
    print("error")