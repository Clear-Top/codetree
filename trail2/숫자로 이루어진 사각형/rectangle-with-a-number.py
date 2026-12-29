n = int(input())

# Please write your code here.
init = 1

for _ in range(n):
    for _ in range(n):
        if init % 10 == 0:
            init += 1
        print(init % 10, end=" ")
        init += 1
    print()