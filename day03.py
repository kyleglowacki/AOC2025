from aocd import get_data
import re

datafile = get_data(day=3, year=2025)
data = datafile.split()
#print(data)

def find_highest(s):
    high = 0
    pos = 0
    for idx,d in enumerate(s):
        if int(d) > high:
            high = int(d)
            pos = idx
    return high, pos

joltage = 0

for bank in data:
    #print(f"Working on {bank}")
    fd,fp = find_highest(bank[:-1])
    sd,sp = find_highest(bank[fp+1:])

    val = int(str(fd) + str(sd))
    joltage += val

print(f"Part 1 Joltage = {joltage}")


## PART 2
joltage = 0
def find_highest_of_length(l, b):
    if l == 1:
        h, p = find_highest(b)
        return h
    if len(b) < l:
        print("ERROR PATH?  Recovering")
        return -1
    # length > 1
    skip = 0 - (l - 1)
    # build a list of all the highest values/positions
    h, p = find_highest(b[:skip])
    bests = []
    bests.append(find_highest_of_length(l-1, b[p+1:]))
    bestbest = bests[0]

    # Combine h with the rest
    return h * pow(10,l-1) + bestbest

for bank in data:
    print(f"Working on {bank}")
    ans = find_highest_of_length(12, bank)
    print(f"Answer = {ans}")
    joltage += ans

print(f"Part 2 Joltage = {joltage}")
# Too high 178885428975535
# correct  173685428989126
