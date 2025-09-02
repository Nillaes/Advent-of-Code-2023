# Day 5 Advent of Code 2023 (AoC 2023) 
# Made by Leonardo "Nillaes" Crocchini
import multiprocessing

file = open("Day 5\input.txt").read().splitlines()

#file = open("Day 5\input - Copy.txt").read().splitlines() # Test input

seeds = file[0][file[0].find("3"):].split(" ") #change the 7 to 3 for the real input to work

# For part 2 the seeds change
realseeds = []
pair = []
for i in range(len(seeds)):
    if not i%2:
        start = int(seeds[i])
    else:
        realseeds.append([start, start + int(seeds[i])])


file = file[2:]
table = []
tables = []

class Table:
    def __init__(self, type, dest, source, rangeSize) -> None:
        self.type = type
        self.dest = dest
        self.source = source
        self.rangeSize = rangeSize
        pass
    
    def clear(self):
        self.type = []
        self.dest = []
        self.source = []
        self.rangeSize = []
        return self

for i in file:
    if "map" in i:
        table = Table(i[0:-5].split("-to-"), [], [], [])
        #table.type = i[0:-5].split("-to-")
    elif i != "":
        vals = i.split(" ")
        table.dest.append(int(vals[0]))
        table.source.append(int(vals[1]))
        table.rangeSize.append(int(vals[2]))
    if i == "" or i == file[-1]:
        tables.append(table)
        #table = Table.clear(table)

def Convert(val, table : Table):
    for i in range(len(table.source)):
        if val >= table.source[i] and val <= table.source[i] + table.rangeSize[i]:
            return table.dest[i] + val - table.source[i]
    return val



#position = []
#for i in seeds:
#    value = i
#    for j in range(len(tables)):
#        value = Convert(int(value), tables[j])
#        #print(value)
#    position.append(value)
#    #print("--------")

def ComputeSeeds(start, end, tables):
    print("Calculating in range {}-{}".format(start, end))
    positions = []
    for i in range(start, end):
        value = i
        for j in range(len(tables)):
            value = Convert(int(value), tables[j])
            #print(value)
        positions.append(value)
    print(str(min(positions)) + "   |    Process complete!")

    #print("--------")

if __name__ == "__main__":
    processes = []
    for i in realseeds:
        processes.append(multiprocessing.Process(target=ComputeSeeds, args=(i[0], i[1], tables, )))
    
    for i in processes:
        i.start()
        
    for i in processes:
        i.join()

#print(position)
#print(seeds)
#print(realseeds)
#print(min(position))