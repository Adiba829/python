n = int(input("Enter the no. of elements:"))
list = list(map(int, input("Enter the elements:").split()))

sumOfList = 0
for val in list:
    sumOfList += int(val)

print("Mean =", sumOfList/n)

list.sort()
if n%2 == 0:
    median = ((list[n//2 - 1])+(list[n//2]))/2
else:
    median = (list[n//2])
print("median=", median)

freq = {}
for val in list:
    freq[val] = freq.get(val, 0) + 1
    print("freq =", freq)
    mode = max(freq, key = freq.get)
print("mode =", mode)

