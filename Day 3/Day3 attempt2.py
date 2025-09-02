# Day 3 Advent of Code 2023 (AoC 2023) 
# Made by Leonardo "Nillaes" Crocchini

from copy import copy

file = open("Day 3\input.txt").read().splitlines()

test = [    "467..114..",
            "...*......",
            "..35..633.",
            "......#...",
            "617*......",
            ".....+.58.",
            "..592.....",
            "......755.",
            "...$.*....",
            ".664.598.."]

USE_TEST_DATA = True
if USE_TEST_DATA: file = test

symbols = set(['*', '-', '%', '/', '#', '&', '$', '=', '@', '+'])
numbers = [str(x) for x in range(10)]

for line in file:
    values = set(line.split("."))
    values = list(values.difference(symbols.add(set([".", ""]))))
    for i in symbols: 
        for j in range(len(values)):
            values[j] = values[j].replace(i, "")

def get_num(line, ind):
    num = ""
    while line[ind] in numbers:
        num += line[ind]
    
    return int("".join(list(num)))

validSum = 0
currentNum = 0
foundNum = False
for line in range(len(file)):
    for chr in range(len(line)):
        if chr not in numbers:
            foundNum = False
        if line[chr] in numbers and not foundNum: # i.e. not line 0
        # check up    
            if not line and not set(file[line-1][chr-1:chr+1]).isdisjoint(symbols):
                foundNum = True
                validSum += get_num(file[line], chr)
        # check down
            elif line != len(file)-1 and not set(file[line+1][chr-1:chr+1]).isdisjoint(symbols):
                foundNum = True
                validSum += get_num(file[line], chr)
        # check back
            elif not chr and file[line][chr-1] in symbols:
                foundNum = True
                validSum += get_num(file[line], chr)
        # check forth
            elif chr != len(file[line])-1 and 
        
    print(values)