# Day 6 Advent of Code 2023 (AoC 2023) 
# Made by Leonardo "Nillaes" Crocchini

file = open("Day 6\input.txt").read().splitlines()


file[0] = file[0][9:]
file[1] = file[1][10:] #stripping the names from the rows

times = file[0].split("     ")
dist = file[1].split("   ")

race = []
comp = []
for i in range(4):
    race = [int(times[i]), int(dist[i])]
    comp.append(race)

tot = 1
for i in comp:
    wins = 0
    for j in range(i[0]):
        result = j * (i[0] - j)
        if result > i[1]: wins += 1
    tot *= wins
    
# For part 2 you have to join the numberst together to make one big number
# Below I am just making this number

part2comp = [int("".join(times)), int("".join(dist))]

winsP2 = 0
for j in range(part2comp[0]):
    result = j * (part2comp[0] - j)
    if result > part2comp[1]: winsP2 += 1
        
print(tot)
print(winsP2)