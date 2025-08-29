def majorityEle(givenNums):
    majorityEle = -1
    votes = 0

    for i in givenNums:
        if votes == 0:
            majorityEle = i
            votes = 1 
        else:
            if majorityEle == i:
                votes += 1
            else:
                votes -= 1
    votes = 0

    for i in givenNums:
        if majorityEle == i:
            votes += 1

    if votes > len(givenNums) // 2:
        return majorityEle
    return -1