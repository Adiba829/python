n = int(input("Enter the no. of elements:"))
list = input().split()

for i in range(n):
    list[i] = int(list[i])

maxCount = 0
maxEle = arr[0]

for i in arr:
    countOfi = 0
    for eachEle in arr:
        if eachEle == i:
            countOfi += 1
    if countOfi > maxCount:
        maxCount = countOfi
        maxEle = i

print("Most frequent element:", maxEle, "with count:", maxCount)




