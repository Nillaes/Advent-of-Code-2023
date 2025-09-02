# Day 2 Advent of Code 2023 (AoC 2023) 
# Made by Leonardo "Nillaes" Crocchini

file = open("Day 2\input.txt").read().splitlines()

MAX_RED = 12
MAX_GREEN = 13
MAX_BLUE = 14

#Part 1

#validIDs = 0
#for i in file:
#    validity = True
#    ID = int(i[5:i.find(":")])
#    i = i[i.find(":")+2:]
#    i = i.replace(";", ",").split(", ")
#    for j in i:
#        j = j.split(" ")
#        if j[1] == "green" and int(j[0]) > MAX_GREEN:
#            print(j) 
#            validity = False
#            break
#        elif j[1] == "blue" and int(j[0]) > MAX_BLUE:
#            print(j) 
#            validity = False
#            break
#        elif j[1] == "red" and int(j[0]) > MAX_RED: 
#            print(j) 
#            validity = False
#            break
#
#    if validity: 
#        validIDs += ID
#
#print(validIDs)

#Part 2

score = 0
for i in file:
    reds= []
    greens = []
    blues = []
    ID = int(i[5:i.find(":")])
    i = i[i.find(":")+2:]
    i = i.replace(";", ",").split(", ")
    for j in i:
        j = j.split(" ")
        if j[1] == "green":
            greens.append(int(j[0])) 
        elif j[1] == "blue":
            blues.append(int(j[0]))
        elif j[1] == "red": 
            reds.append(int(j[0]))
    score += max(reds) * max(blues) * max(greens)
    
print(score)


