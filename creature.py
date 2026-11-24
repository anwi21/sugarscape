class Creature:
    def __init__(self, creatureID, birthday, cell, configuration):
        self.ID = creatureID
        self.born = birthday
        self.cell = cell
        self.debug = cell.environment.sugarscape.debug

        self.maxAge = configuration["maxAge"]
        self.age = 0
        self.alive = True

        self.sugarMetabolism = configuration["sugarMetabolism"]
        self.spiceMetabolism = configuration["spiceMetabolism"]


    def findCreatureNeighbors(self, cell=None):
        if cell is None:
            cell = self.cell

        north = cell.findNorthNeighbor()
        south = cell.findSouthNeighbor()
        east = cell.findEastNeighbor()
        west = cell.findWestNeighbor()

        neighborCells = [north,south,east,west,
                         north.findEastNeighbor() if north is not None else None,
                         north.findWestNeighbor() if north is not None else None,
                         south.findEastNeighbor() if south is not None else None,
                         south.findWestNeighbor() if south is not None else None
                        ]

        creatureNeighbors = []

        for neighborCell in neighborCells:
            if neighborCell is not None and neighborCell is not cell:
                if neighborCell.creature is not None and neighborCell not in creatureNeighbors:
                    creatureNeighbors.append(neighborCell)


        return len(creatureNeighbors)

    def shouldSurvive(self):
        neighborCount = self.findCreatureNeighbors()
        
        # Creatures only survive if the neighbor count is 2-3
        return neighborCount == 2 or neighborCount == 3

    def canReproduce(self, cell):
        # Creatures can only reproduce into empty cells
        if cell.agent is not None or cell.creature is not None:
            return False

        # Exactly 3 neighboring creatures produces a new creature
        return self.findCreatureNeighbors(cell) == 3

    def doAging(self):
        if self.isAlive() == False:
            return

        self.age += 1

        if self.age >= self.maxAge and self.maxAge != -1:
            self.doDeath()

    def doDeath(self):
        self.alive = False

    def isAlive(self):
        return self.alive