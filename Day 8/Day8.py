# Day 8 Advent of Code 2023 (AoC 2023) 
# Made by Leonardo "Nillaes" Crocchini

file = open("Day 8\input.txt").read().splitlines()

test = ["RL",
        "",
        "AAA = (BBB, CCC)",
        "BBB = (DDD, EEE)",
        "CCC = (ZZZ, GGG)",
        "DDD = (DDD, DDD)",
        "EEE = (EEE, EEE)",
        "GGG = (GGG, GGG)",
        "ZZZ = (ZZZ, ZZZ)"
        ]

USE_TEST_DATA = False
if USE_TEST_DATA: file = test

directionMap = {"L": 0,
                "R": 1
                }


instr = file[0]
nodes = file[2:]
nodeMap = {}

for i in nodes:
    pair = i.split("=")
    directions = pair[1].split(",")
    nodeMap[pair[0][:-1]] = [directions[0][2:], directions[1][1:-1]]
    
pos = "AAA"
instCount = 0
while pos != "ZZZ":
    options = nodeMap[pos]
    pos = options[directionMap[instr[instCount % len(instr)]]]
    instCount += 1

print(instCount)