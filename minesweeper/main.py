import random as r

def fieldmaker(difficulty = 'easy'):
    """
    Makes minesweep field (matrix), with mines randomly inserted - O(n)!
    Currently missing features: 
    - A value on each position indicating how many adjacent mines exist. Could maybe do a tuple at each position,
    something like (isMine, adjacentMineCount), but explore other avenues!
    - Input validation
    """
    # make an empty field
    difficultyMap = {        #makes it possible to select game difficulty, tuples are (dimensions, mine count)
        'easy': (8, 10),
        'medium': (15, 40),
        'hard': (22, 99)
    }
    dimensions, mineCount = difficultyMap[difficulty]
    field = [[0] * dimensions for _ in range(dimensions)]
    #generate mine positions
    filled = set() # gonna be filled with (row, col) tuples
    for _ in range(mineCount):
        while True:
            row = r.randint(0, dimensions - 1) # -1 since count starts at 0
            col = r.randint(0, dimensions - 1) # same here
            if (row, col) not in filled:
                filled.add((row, col))    #add position to the set if it doesn't already exist
                field[row][col] = 1       #and then add the mine to the field
                break
    return field

