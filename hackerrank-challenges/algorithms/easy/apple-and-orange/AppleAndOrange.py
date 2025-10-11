# The function accepts following parameters:
#  1. INTEGER s
#  2. INTEGER t
#  3. INTEGER a
#  4. INTEGER b
#  5. INTEGER_ARRAY apples
#  6. INTEGER_ARRAY oranges

def definePositions(tree, fruits):
    return [tree + fruit for fruit in fruits]
    
def onTheHouse(s, t, fruits_position):
    return [
        fruit for fruit in fruits_position
        if fruit >= s and fruit <= t
    ]

def countApplesAndOranges(s, t, a, b, apples, oranges):
    # Write your code here
    apples_position = definePositions(a, apples)
    oranges_position = definePositions(b, oranges)
    apples_on_the_house = onTheHouse(s, t, apples_position)
    oranges_on_the_house = onTheHouse(s, t, oranges_position)
    return [len(apples_on_the_house), len(oranges_on_the_house)]