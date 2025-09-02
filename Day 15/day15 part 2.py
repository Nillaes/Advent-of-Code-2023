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

inst = 0
HashMap = {} 

#initialize the hashmap:
for i in range(256):
    HashMap[i] = [[], []]

#   The hashmap at every position contains two arrays 
#   The first contains the label of a lens
#   The second contains the focal length of the lenses
#   The lenses in both arrays need to be in the same order
#   hashmap[0] = [[len1, len2, len3],[foc1, foc2, foc3]]

for i in file:
    if "-" in i: 
        label = i[:-1]
        target = calc_hash(label)
        
        if label in HashMap[target][0]:
            ind = HashMap[target][0].index(label)
            HashMap[target][0].pop(ind)
            HashMap[target][1].pop(ind)

    else:
        label = i[:-2]
        target = calc_hash(label)
        focalLength = int(i[-1])
        
        if label in HashMap[target][0]:
            ind = HashMap[target][0].index(label)
            HashMap[target][1][ind] = focalLength
        else:
            HashMap[target][0].append(label)
            HashMap[target][1].append(focalLength)
        
focalPower = 0
for i in range(len(HashMap)):
    if len(HashMap[i][0]):
        for j in range(len(HashMap[i][1])):
            focalPower += (i+1) * HashMap[i][1][j] * (j+1)

print(focalPower)