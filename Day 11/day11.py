# Day 11 Advent of Code 2023 (AoC 2023) 
# Made by Leonardo "Nillaes" Crocchini
from copy import copy

file = open("Day 11\input.txt").read().splitlines()

test = ["...#......",
        ".......#..",
        "#.........",
        "..........",
        "......#...",
        ".#........",
        ".........#",
        "..........",
        ".......#..",
        "#...#....."]

USE_TEST_DATA = False
if USE_TEST_DATA: file = test

expFactor = 999999

class Galaxy:
    def __init__(self, mapCoord : list) -> None:
        self.mapCoord = mapCoord
        self.realCoord = copy(mapCoord)
        pass

def updateCoords(coord : int, axis : list):
    for gal in galaxies:
        if gal.mapCoord[0] > coord:
            gal.realCoord[0] = gal.realCoord[0] + (axis[0] * expFactor)
        if gal.mapCoord[1] > coord:
            gal.realCoord[1] = gal.realCoord[1] + (axis[1] * expFactor)
        

galaxies = []
for y, line in enumerate(file):
    for x, cell in enumerate(line):
        if cell == "#":
            found = True
            gal = Galaxy([y, x])
            galaxies.append(gal)

YsWithGalaxies = []
XsWithGalaxies = []
for i in galaxies:
    YsWithGalaxies.append(i.mapCoord[0])
    XsWithGalaxies.append(i.mapCoord[1])

for i in range(len(file)):
    if i not in YsWithGalaxies:
        updateCoords(i, [1, 0])
    if i not in XsWithGalaxies:
        updateCoords(i, [0, 1])

totalDist = 0        
for i in galaxies:
    for j in galaxies:
        if i is not j:
            totalDist += abs(i.realCoord[0]-j.realCoord[0]) + abs(i.realCoord[1]-j.realCoord[1])
    print("{}   |   {}".format(i.mapCoord, i.realCoord))

print(int(totalDist/2))