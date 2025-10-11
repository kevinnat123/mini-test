# The function is expected to return a STRING.
# The function accepts following parameters:
#  1. INTEGER x1
#  2. INTEGER v1
#  3. INTEGER x2
#  4. INTEGER v2

def kangaroo(x1, v1, x2, v2):
    # Write your code here
    numer = x1 - x2
    denom = v2 - v1
    
    if denom == 0:
        return "YES" if numer == 0 else "NO"
    if numer % denom == 0 and numer / denom >= 0:
        return "YES"
    return "NO"