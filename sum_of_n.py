n = int(input("Enter no. of elements: "))

my_list = input().split()

for i in range(n):
    my_list[i] = int(my_list[i])

print(sum(my_list))
