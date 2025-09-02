# Day 1 Advent of Code 2023 (AoC 2023) 
# Made by Leonardo "Nillaes" Crocchini

file = open("Day 1\input.txt").read().splitlines()

sum = 0
numbers = [str(x) for x in range(10)] + ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
Snumbers = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
spelledDict = {Snumbers[x]: x for x in range(10)}

for i in file:
    nums = {}
    for j in numbers:
        last = -1
        # looking for the number in the string
        # this is a terrible solution since if there where more than 5 occurences of the same number it would fail
        # this is dogshit
        for k in range(5):
                index = i.find(j, min(last+1,len(i)))
                if index > -1:
                    last = index
                    nums[index] = j
    # Converting numbers to digits 
    for j in nums:
        if nums[j] in ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]:
            nums[j] = spelledDict[nums[j]]
            
    # making sure we have intgers all around and no strings left over (inefficient btw)     
    for h in nums:
        nums[h] = int(nums[h])
    
    sum += nums[min(nums)]*10 + nums[max(nums)]
    
    # used for part one
    #num = [x for x in i if x in numbers]
    #sum += int(num[0])*10 + int(num[-1])
    
print(sum)
