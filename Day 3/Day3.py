# Day 3 Advent of Code 2023 (AoC 2023) 
# Made by Leonardo "Nillaes" Crocchini

file = open("Day 3\input.txt").read().splitlines()

test = [   "467..114..",
                "...*......",
                "..35..633.",
                "......#...",
                "617*......",
                ".....+.58.",
                "..592.....",
                "......755.",
                "...$.*....",
                ".664.598.."]

symbols = ['*', '-', '%', '/', '#', '&', '$', '=', '@', '+']
numbers = [str(x) for x in range(10)]
numberarr = []
oldLine = -10

def GetNumber(line, pos):
    line = list(line)
    num = []
    global currentLine
    global oldLine
    
    for i in range(5):
        if line[pos] not in numbers or pos == 0:
            #count forward
            j = 1
            if line[pos] not in numbers: pos += 1
            while line[pos] in numbers:
                num.append(line[pos])
                if pos == len(line)-1: break
                pos += 1
                pos = max(0, min(pos, len(line)-1))
                j +=1
            n = int("".join(num))
            if oldLine != currentLine: numberarr.append(n)
            break
        pos -= 1
    oldLine = currentLine
    return n

for j in range(len(file)):
    line = file[j]
    currentLine = j
    for i in range(len(line)):
        if line[i] in symbols:
            found = False
            # Back
            if line[max(i-1,0)] in numbers:
                GetNumber(line, max(i-1,0))
            # Forward
            if line[min(i+1,len(line))] in numbers:
                GetNumber(line, min(i+1,len(line)))
            # Up
            if file[max(j-1,0)][i] in numbers:
                GetNumber(file[max(j-1,0)], i)
            # Down
            if file[min(j+1,len(file))][i] in numbers:
                GetNumber(file[min(j+1,len(file))], i)
            # Top-left
            if file[max(j-1, 0)][max(i-1, 0)] in numbers:
                GetNumber(file[max(j-1, 0)], max(i-1, 0))
            # Top-right
            if file[max(j-1, 0)][min(i+1, len(line))] in numbers:
                GetNumber(file[max(j-1, 0)], min(i+1, len(line)))
            # Bottom-left
            if file[min(j+1,len(file))][max(i-1, 0)] in numbers:
                GetNumber(file[min(j+1,len(file))], max(i-1, 0))
            # Bottom-right
            if file[min(j+1,len(file))][min(i+1, len(line))] in numbers:
                GetNumber(file[min(j+1,len(file))], min(i+1, len(line)))
print(numberarr)   
print(sum(numberarr)) 
