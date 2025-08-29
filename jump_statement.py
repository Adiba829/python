limit = 10
currSum = 0

while True:
    num = int(input())
    if currSum + num > limit:
        print(currSum, "limit reached")
        break
    currSum += num