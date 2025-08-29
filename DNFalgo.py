def dnfAlgo(givenNums):
    n = len(givenNums)
    low = 0
    mid = 0
    high = n - 1

    while mid < high:
        if givenNums[mid] == 0:
            givenNums[low], givenNums[mid] = givenNums[mid], givenNums[low]
            #swap = (low, mid, givenNums)
            low += 1
            mid += 1
        elif givenNums[mid] == 1:
            mid += 1
        else:
            givenNums[mid], givenNums[high] = givenNums[high], givenNums[mid]
            #swap = (mid, high, givenNums)
            high -= 1

    return givenNums