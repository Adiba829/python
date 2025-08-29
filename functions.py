def add(*numbers):
    ans = 0
    for num in numbers:   # iterate over all arguments
        ans += num
    return ans

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

sum1 = add(a, b, 8)   # using three arguments
sum2 = add(a, b)      # using two arguments

print(sum1, sum2)
