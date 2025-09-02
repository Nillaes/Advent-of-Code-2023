# Day 8 Advent of Code 2023 (AoC 2023) 
# Made by Leonardo "Nillaes" Crocchini
from math import lcm

file = open("Day 8\input.txt").read().splitlines()

test = ["LR",
        "",
        "11A = (11B, XXX)",
        "11B = (XXX, 11Z)",
        "11Z = (11B, XXX)",
        "22A = (22B, XXX)",
        "22B = (22C, 22C)",
        "22C = (22Z, 22Z)",
        "22Z = (22B, 22B)",
        "XXX = (XXX, XXX)"
        ]

USE_TEST_DATA = False
if USE_TEST_DATA: file = test

directionMap = {"L": 0,
                "R": 1
                }


instr = file[0]
nodes = file[2:]
nodeMap = {}
pos = []
goals = []
for i in nodes:
    pair = i.split("=")
    directions = pair[1].split(",")
    nodeMap[pair[0][:-1]] = [directions[0][2:], directions[1][1:-1]]
    if pair[0][2] == "A":
        pos.append(pair[0][:-1])
    elif pair[0][2] == "Z":
        goals.append(pair[0][:-1])   

instCount = 0
LCM = []
while not set(pos).issubset(goals):
    for i in range(len(pos)):
        if pos[i] in goals:
            LCM.append(instCount)    
        options = nodeMap[pos[i]]
        pos[i] = options[directionMap[instr[instCount % len(instr)]]]
    if len(LCM) == len(goals):
        break
    instCount += 1

print(LCM)
print(lcm(*LCM))