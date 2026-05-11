import random as r

class cell():
    """
    Attempt at implementing adjacent mine count and mine presence on the same object!
    """
    def __init__(self): #basic init, just create empty cell
        self._isMine = False
        self._mineCount = 0
    def incrementMineCount(self): #basic incrementing function for later adjacent mine counts
        self._mineCount += 1
    def assignMine(self): #basic bool switch when mine is assigned to cell
        self._isMine = True
    def __repr__(self):   #quirky repr that just prints mine if that position is a mine, otherwise it produces adjacent mine count.
        return "mine" if self._isMine else f"{self._mineCount}" 


def fieldmaker(difficulty = 'easy'):
    """
    Makes minesweep field (matrix), with mines randomly inserted - O(n)!
    Currently missing features: 
    - A value on each position indicating how many adjacent mines exist. Could maybe do a tuple at each position,
    something like (isMine, adjacentmineTotal), but explore other avenues!
    - Input validation
    """
    # make an empty field
    difficultyMap = {        #makes it possible to select game difficulty, tuples are (dimensions, mine count)
        'easy': (8, 10),
        'medium': (15, 40),
        'hard': (22, 99)
    }
    dimensions, mineTotal = difficultyMap[difficulty]
    field = [[cell() for _ in range(dimensions)] for _ in range(dimensions)]    #generate mine positions
    filled = set() # gonna be filled with (row, col) tuples
    for _ in range(mineTotal):
        while True:
            row = r.randint(0, dimensions - 1) # -1 since count starts at 0
            col = r.randint(0, dimensions - 1) # same here
            if (row, col) not in filled:
                filled.add((row, col))    #add position to the set if it doesn't already exist
                field[row][col].assignMine()       #and then add the mine to the field
                break
    return field

test = fieldmaker()
print(test)