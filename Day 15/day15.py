# Day 15 Advent of Code 2023 (AoC 2023) 
# Made by Leonardo "Nillaes" Crocchini

file = open("input.txt").read().split(",")
file[-1] = file[-1].removesuffix("\n")

test = ["rn=1",
        "cm-",
        "qp=3",
        "cm=2",
        "qp-",
        "pc=4",
        "ot=9",
        "ab=5",
        "pc-",
        "pc=6",
        "ot=7"]

USE_TEST_DATA = False
if USE_TEST_DATA: file = test

def calc_hash(string : str):
    hsh = 0
    for i in list(string):
        hsh += ord(i)
        hsh = (hsh * 17) % 256
        pass
    return hsh


sum = 0
for i in file:
    sum += calc_hash(i)
    
print(sum)