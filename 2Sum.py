def solve(givenNums, target):
    givenNums.sort()
    start = 0
    end = len(givenNums) - 1

    while start < end:
        currSum = givenNums[start] + givenNums[end]
        if currSum == target:
            return [givenNums[start], givenNums[end]]
        elif currSum < target:
            start += 1
        else:
            end -= 1 #if currSum > target
    return None

