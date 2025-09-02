# Day 10 Advent of Code 2023 (AoC 2023) 
# Made by Leonardo "Nillaes" Crocchini

file = open("Day 10\input.txt").read().splitlines()

test = ["..F7.",
        ".FJ|.",
        "SJ.L7",
        "|F--J",
        "LJ..."]

USE_TEST_DATA = False
if USE_TEST_DATA: file = test


class Cell:
    def __init__(self, ID : int, content: str, coord : list) -> None:
        self.ID = ID
        self.content = content
        self.coord = coord
        self.connectedNodes = []
        self.visited = False
        self.distFromOrig = "Not Visited"
        pass
    
    def addConnection(self, ID):
        self.connectedNodes.append(ID)
    
    def visit(self):
        self.visited = True
    
    def setDist(self, dist):
        if self.distFromOrig == "Not Visited":
            self.distFromOrig = dist
    
    
YMAX = len(file)
XMAX = len(file[0])

## GENERATE ALL CELLS
map = {}  
IDmap = {}  # This is because i want to be able to access cells by ID
ID = 0
for i in range(YMAX):
    for j in range(XMAX):
        ID += 1
        cell = Cell(ID, file[i][j], [i, j])
        map[str([j, i])] = cell
        IDmap[ID] = cell
        
## MAP GENERATION
connectionMap = { ".": "",
                "S": "UDLR",
                "-": "LR",
                "|": "UD",
                "L": "UR",
                "J": "UL",
                "F": "DR",
                "7": "DL"}

startingCell = 0

for i in map:
    currentCell = map[i]
    xCoord = currentCell.coord[1]
    yCoord = currentCell.coord[0]
    if currentCell.content == "S": #checking if we are on the starting cell and saving it for later
        startingCell = currentCell        
    for k in list(connectionMap[currentCell.content]):
            if k == "U": #Checks connection UP
                cellU = map[str([xCoord, max(0, yCoord-1)])] # X coordinate is unchanged and Y coordinate is 1 less 
                if cellU.ID != currentCell.ID: # Making sure that "cell" is not the same cell that we are on 
                    if "D" in list(connectionMap[cellU.content]):
                        currentCell.addConnection(cellU.ID)
                        #connection found
                        
            elif k == "D": #Checks connection DOWN
                cellD = map[str([xCoord, min(YMAX-1, yCoord+1)])] # X coordinate is unchanged and Y coordinate is 1 more
                if cellD.ID != currentCell.ID:
                    if "U" in list(connectionMap[cellD.content]):
                        currentCell.addConnection(cellD.ID)
                        #connection found
                        
            elif k == "L": #Checks connection LEFT
                cellL = map[str([max(0, xCoord-1), yCoord])] # X coordinate is 1 less and Y coordinate is unchanged
                if cellL.ID != currentCell.ID:
                    if "R" in list(connectionMap[cellL.content]):
                        currentCell.addConnection(cellL.ID)
                        #connection found
                        
            elif k == "R": #Checks connection RIGHT
                cellR = map[str([min(XMAX-1, xCoord+1), yCoord])] # X coordinate is 1 more and Y coordinate is unchanged
                if cellR.ID != currentCell.ID:
                    if "L" in list(connectionMap[cellR.content]):
                        currentCell.addConnection(cellR.ID)
                        #connection found
    #print("ID: {}   |   {}  :Connected Nodes    |   Coord: {}".format(currentCell.ID, currentCell.connectedNodes, currentCell.coord))

print("Map generation completed \nStarting Cell: " + str(startingCell.ID))

# BREADTH FIRST SEARCH ALGORITHM
startingCell.visit()
startingCell.setDist(0)
queue = [startingCell.ID]
queueUpdate = []

dist = 0
visitedCells = 0
while queue:
    #print("Queue: {}   |   V Cells: {}  |   Dist: {}".format(queue, visitedCells, dist))
    cell = queue[0]
    queue.pop(0)
    classCell = IDmap[cell]
    classCell.setDist(dist)
    for connection in classCell.connectedNodes:
        cell = IDmap[connection]
        if not cell.visited and cell.ID not in queue:
            queueUpdate.append(connection)
            cell.visit()
            visitedCells +=1
    if queue == []:
        dist += 1
        queue += queueUpdate
        queueUpdate = []

maxDist = 0
for i in IDmap:
    cell = IDmap[i]
    if cell.visited and cell.distFromOrig >= maxDist: 
        maxDist = cell.distFromOrig

print(maxDist)