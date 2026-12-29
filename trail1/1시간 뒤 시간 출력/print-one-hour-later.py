# 입력값의 1시간뒤

h, m = map(int, input().split(':'))

if 1<=h<=22 and 0<=m<=60:
    print(f"{h+1}:{m}")
else:
    print("error")