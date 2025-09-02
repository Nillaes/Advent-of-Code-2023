# Day 7 Advent of Code 2023 (AoC 2023) 
# Made by Leonardo "Nillaes" Crocchini

file = open("Day 7\input.txt").read().splitlines()

test = ["32T3K 765",
        "T55J5 684",
        "KK677 28",
        "KTJJT 220",
        "QQQJA 483",
        "TAK9T 659",
        "34QK8 514",
        "23273 199",
        "T8TT8 318",
        "333TT 101",
        "5A955 482",
        "TT5KJ 784",
        "KK22A 234",
        "QQ33A 334"]


class Hand:
    def __init__(self, cards : str, bid : int, scoreScore : int) -> None:
        self.cards = cards
        self.bid = bid
        self.score = scoreScore
        self.val = 0
        self.maxCard = ""
        self.maxCard2 = ""
        pass
    
    def setVal(self, value):
        self.val = value
        
    def setCard(self, card):
        self.maxCard = card
        
    def setCard2(self, card):
        self.maxCard2 = card
        
matchDict = {   1: "High Card",
                2: "Pair",
                3: "Two Pairs",
                4: "Three of a Kind",
                5: "House",
                6: "Four of a Kind",
                7: "Five of a Kind"
}

MatchCards = {  1: 1,
                2: 100,
                3: 1000,
                4: 10000,
                5: 100000,
                6: 1000000,
                7: 10000000,
                8: 100000000,
                9: 1000000000,
                10: 10000000000,
                11: 100000000000,
                12: 1000000000000,
                13: 10000000000000}

def ComputeScore(hand):
    score = 1
    for i in "23456789TJQKA":
        occur = hand.cards.count(i)
        match occur:
            case 5:
                if hand.val < 7: 
                    hand.setVal(7)
                    hand.setCard(i)
            case 4:
                if hand.val < 6: 
                    hand.setVal(6 + hand.cards.count("J"))
                    hand.setCard(i)
            case 3:
                if list(hand.cards.replace(i, ""))[0] == list(hand.cards.replace(i, ""))[1] and  + hand.cards.count("J") == 2:
                    if hand.val < 7: 
                        hand.setVal(7)
                        hand.setCard(i)
                if list(hand.cards.replace(i, ""))[0] == list(hand.cards.replace(i, ""))[1] and  + hand.cards.count("J") == 1:
                    if hand.val < 6: 
                        hand.setVal(6)
                        hand.setCard(i)
                else:    
                    if hand.val < 4: 
                        hand.setVal(4 + hand.cards.count("J"))
                        hand.setCard(i)
            case 2:
                found = False
                for j in ("23456789TJQKA".replace(i, "-")):
                    second = hand.cards.count(j)
                    if second == 2:
                        if j == "J":
                            if hand.val < 6: 
                                hand.setVal(6 + hand.cards.count("J"))
                                hand.setCard(i)
                        found = True
                        if hand.val < 3: 
                            hand.setVal(3)
                            #hand.setCard(i + j)
                            hand.setCard("23456789TJQKA"[max("23456789TJQKA".index(j), "23456789TJQKA".index(i))])
                            hand.setCard2("23456789TJQKA"[min("23456789TJQKA".index(j), "23456789TJQKA".index(i))])

                if not found:
                    if hand.cards.count("J"):
                        if hand.val < 2: 
                            hand.setVal(2 + hand.cards.count("J"))
                            hand.setCard(i)
                    if hand.val < 2: 
                        hand.setVal(2)
                        hand.setCard(i)
            case 1:
                if hand.val < 1: 
                    hand.setVal(1 + hand.cards.count("J"))
                    Max = 0
                    for j in hand.cards:
                        if "23456789TJQKA".index(j) > Max: Max = "23456789TJQKA".index(j)
                    hand.setCard("23456789TJQKA"[Max])
    
    newString = "23456789TJQKA"
    ##for j in list(hand.maxCard):
    ##    newString = newString.replace(j, "-")
    #count = 0
    #for j in hand.cards:
    #    #if j in hand.maxCard:
    #    #    score += MatchCards[13] * 5
    #    if j in newString:
    #        #score += MatchCards[newString.index(j) + 1]
    #        score += (50 ** hand.cards.count(j)) ** (newString.index(j) + 1)
    #        count += hand.cards.count(j)
    #    if count >= 5: break
    
    #newString = "23456789TJQKA".replace(hand.maxCard, "-")
    for j in range(len(hand.cards)):
        score += newString.index(hand.cards[4-j]) * (13 ** j) 
    
    
    return score


hands = []
for i in file:
    hand = i.split(" ")
    play = Hand(hand[0], int(hand[1]), 0)
    hands.append(play)
    
for i in hands:
    i.score = ComputeScore(i)

hands.sort(key= lambda x: [x.val, x.score])

winnings = 0
for i in range(len(hands)):
    winnings += ((i+1) * hands[i].bid)

    
print(winnings)