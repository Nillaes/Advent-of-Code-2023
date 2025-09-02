# Day 16 Advent of Code 2023 (AoC 2023) 
# Made by Leonardo "Nillaes" Crocchini

file = open("Day 16\input.txt").read().splitlines()

test = [".|...R....",
        "|.-.R.....",
        ".....|-...",
        "........|.",
        "..........",
        ".........RR",
        "....M.RR..",
        ".-.-M..|..",
        ".|....-|.RR",
        "..MM.|...."]

USE_TEST_DATA = False
if USE_TEST_DATA: file = test

direc = {
    "U" : (0, -1),
    "D" : (0, 1),
    "L" : (-1, 0),
    "R" : (1, 0)
    }

rotateMap = ["U", "R", "D", "L"]

class Beam:
    def __init__(self, coord : tuple, direction : str) -> None:
        self.coord = coord
        self.direction = direction
        pass


mapList = {}


for i in range(len(file)):
    for j in range(len(file[i])):
        mapList[(j, i)] = file[i][j]


startBeam = Beam((0, 0), "R")
activeBeams = [startBeam]
test = True

chargedCells = {(startBeam.coord, startBeam.direction) : True}

while activeBeams:
    for beam in activeBeams:
        direction = direc[beam.direction]
        if not test:
            nextCell = tuple([beam.coord[0] + direction[0], beam.coord[1] + direction[1]])
            beam.coord = nextCell
        else:
            nextCell = beam.coord

        # Check if beam is ded and remove it if it is
        if nextCell[0] < 0 or nextCell[0] >= len(file[0]):
            #print("killed a beam at {} direction {}".format(beam.coord, beam.direction))
            activeBeams.remove(beam)
        if nextCell[1] < 0 or nextCell[1] >= len(file):
            #print("killed a beam at {} direction {}".format(beam.coord, beam.direction))
            activeBeams.remove(beam)
        
        # Delete the beam if we already had a beam in the same position and with the same direction
        if (beam.coord, beam.direction) in chargedCells and not test:
            #print("killed a beam at {} direction {}".format(beam.coord, beam.direction))
            activeBeams.remove(beam)
        
        if beam in activeBeams:  
            # If it's not then we update the beam
            chargedCells[(beam.coord, beam.direction)] = True
            #print("{}   |   {}  |   {}  |   {}".format(beam.coord, beam.direction, nextCell, mapList[nextCell]))
            
            match mapList[nextCell]:
                case ".":
                    # if it is a "." we don't need to do anything
                    pass
                
                case "R":
                    match beam.direction:
                        case "U":
                            beam.direction = "L"
                        case "D":
                            beam.direction = "R"
                        case "L":
                            beam.direction = "U"
                        case "R":
                            beam.direction = "D"
                
                case "M":
                    match beam.direction:
                        case "U":
                            beam.direction = "R"
                        case "D":
                            beam.direction = "L"
                        case "L":
                            beam.direction = "D"
                        case "R":
                            beam.direction = "U"
                
                case "|":
                    if beam.direction in ["L", "R"]: # If we hit the splitter then we split the beam in two
                        beam.direction = "U"
                        activeBeams.append(Beam(beam.coord, "D"))
                    pass
                
                case "-":
                    if beam.direction in ["U", "D"]:
                        beam.direction = "L"
                        activeBeams.append(Beam(beam.coord, "R"))
                    pass
    test = False

bigstring = ""  
for i in range(len(file)):
    string = ""
    for j in range(len(file[0])):
        for k in rotateMap:
            if tuple([(j, i), k]) in chargedCells:
                string += "#"
                break
        else:
            string += "."
    bigstring += string
    print(string)

print(bigstring.count("#"))

