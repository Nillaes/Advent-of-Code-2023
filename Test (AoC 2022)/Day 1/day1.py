# AoC 2022 Day 1

file = open("Test (AoC 2022)\Day 1\input.txt").readlines()

elves = []
elf = []
for i in range(len(file)):
	if file[i] == '\n': 
		elves.append(elf)
		elf = []
	else:
		elf.append(int(file[i]))

TC = []
for i in elves:
    TC.append(sum(i))
TCsorted = sorted(TC, reverse=True)
print((TCsorted[0]+TCsorted[1]+TCsorted[2]))