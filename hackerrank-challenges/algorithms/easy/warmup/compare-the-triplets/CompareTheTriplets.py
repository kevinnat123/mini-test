def compareTriplets(a, b):
    # Write your code here
    pointA = 0
    pointB = 0
    if len(a) == len(b):
        for x in range(len(a)):
            if a[x] > b[x]:
                pointA += 1
            elif a[x] < b[x]:
                pointB += 1
    return [pointA, pointB]