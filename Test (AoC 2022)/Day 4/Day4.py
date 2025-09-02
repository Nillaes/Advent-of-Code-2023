#AoC 2022 day 4

file = open("Test (AoC 2022)\Day 4\test.txt").read().splitlines()
pairs = 0

input = []
for i in file:
    line = i.split(",")
    input.append([line[0].split("-"), line[1].split("-")])
    
for i in input:
    if i[0][0] <= i[1][0] and i[0][1] >= i[1][1]: pairs += 1
    elif i[1][0] <= i[0][0] and i[1][1] >= i[0][1]: pairs += 1
    print(i[0][0])
    print(i[0][1])
    print(i[1][0])
    print(i[1][1])
    
print(pairs)
