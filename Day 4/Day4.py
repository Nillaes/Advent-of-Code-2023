# Day 4 Advent of Code 2023 (AoC 2023) 
# Made by Leonardo "Nillaes" Crocchini

file = open("Day 4\input.txt").read().splitlines()

n = 3
score = 0
nBoards = [1 for x in file]
for i in file:
    ID = int(i[5:i.find(":")])
    i = i[i.find(":")+2:]
    winNums = [int(i.split(" | ")[0][j:j+n]) for j in range(0, len(i.split(" | ")[0]), n)]
    nums = [int(i.split(" | ")[1][j:j+n]) for j in range(0, len(i.split(" | ")[1]), n)]
    
    x = 0
    for j in nums:
        if j in winNums:
            x += 1
    oldx = x
    if oldx > 0:
        for j in range(ID, ID + oldx):
            nBoards[j] += 1 * nBoards[ID-1]
print(sum(nBoards))