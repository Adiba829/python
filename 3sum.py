def solve(givenNums, target):
    temp = givenNums.copy()
    temp.sort()

    for k in range(len(temp)):
        tempTarget = target
        tempTarget -= givenNums[k] 

        start = k + 1
        end = len(temp) - 1 

        while start < end: 
            currSum = givenNums[start] + givenNums[end]    

            if currSum == tempTarget:
                ans = []

                for i in range(len(temp)):
                    if givenNums[start] == temp[i] or givenNums[end] == temp[i] or givenNums[k] == temp[i]:
                        ans.append((start, i))
                return ans
            
            if currSum > target:
                end -= 1
            else:
                start += 1
    return None
givenNums = [12, 3, 4, 1, 6, 9]
print(solve(givenNums, 24))