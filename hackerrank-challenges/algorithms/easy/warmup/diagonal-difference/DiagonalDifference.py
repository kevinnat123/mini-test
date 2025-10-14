def diagonalDifference(arr):
    # Write your code here
    left_to_right = int()
    right_to_left = int()
    
    for x in range(0, len(arr)):
        left_to_right += arr[x][x]
        
    y = len(arr) - 1
    for x in range(0, len(arr)):
        right_to_left += arr[x][y]
        y -= 1
        
    return abs(left_to_right - right_to_left)