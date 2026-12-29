id_front, id_back = map(int, input().split('-'))

if id_front <= 999999 and id_back <= 9999999:
    print(id_front, id_back, sep="")
else:
    print("error")