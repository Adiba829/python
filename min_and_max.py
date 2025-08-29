n = int(input("Enter no. of elements: "))

list = list(map(int, input().split()))

max = list[0]
min = list[0]

for val in list:
    if val > max:
        max = val

    if val < min:
        min = val

print(min, max)
