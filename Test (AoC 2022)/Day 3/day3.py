# AoC 2022 Day 3

file = open("Test (AoC 2022)\Day 3\input.txt").read().splitlines()

alphabet = {chr(x):(x-ord("a")+1) for x in range(ord("a"), ord("z")+1)} | {chr(x):(x-ord("A")+27) for x in range(ord("A"), ord("Z")+1)}
score = 0

#for i in file:
#    p1 = i[0:len(i)//2]
#    p2 = i[len(i)//2:]
#    
#    for j in list(p1):
#        if j in list(p2): 
#            score += alphabet[j]
#            print(p1 + "    ||    " + p2 + "    ||    " + str(alphabet[j]) + j)
#            break

for i in range(len(file)//3):
    
    for j in list(file[i*3]):
        if j in list(file[(i*3)+1]) and j in list(file[(i*3)+2]):
            score += alphabet[j]
            print(file[(i*3)+2] + "   ||   " + file[(i*3)+1] + "   ||   " + file[(i*3)] + "   ||   " + str(alphabet[j]) + j)
            break
print(alphabet)
print(score)