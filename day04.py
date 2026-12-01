from aocd import get_data
import re

data = get_data(day=4, year=2025)
lines = data.split()

X = 0
Y = 1

nearby = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]

lines2 = ["..@@.@@@@.",
         "@@@.@.@.@@",
         "@@@@@.@.@@",
         "@.@@@@..@.",
         "@@.@@@@.@@",
         ".@@@@@@@.@",
         ".@.@.@.@@@",
         "@.@@@.@@@@",
         ".@@@@@@@@.",
         "@.@.@@@.@."]


def check(grid, pos, off):
    # Return 1 if roll, 0 otherwise
    #IndexError on overflow but -1 maps to last items
    if pos[X]+off[X] < 0:
        return 0
    if pos[Y]+off[Y] < 0:
        return 0
    
    try:
        if grid[pos[Y]+off[Y]][pos[X]+off[X]] == "@":
            #print(f"Check grid at {pos} {off}")
            return 1
        else:
            return 0
    except IndexError:
        return 0
    return 0

# Part 1 access @
access = 0
for y,line in enumerate(lines):
    for x,roll in enumerate(line):
        if roll == '@':
            pos = (x,y)
            # Check locations nearby
            cnt = 0
            for loc in nearby:
                cnt += check(lines,pos,loc)
            if cnt < 4:
                #print(f"Roll at {pos} is accessible")
                access += 1
# Too high 1460
print(access)


# Part 2 remove
removes = []
done = False
rcnt = 0
while not done:
    print(f"Removing... {rcnt}")
    for y,line in enumerate(lines):
        for x,roll in enumerate(line):
            if roll == '@':
                pos = (x,y)
                # Check locations nearby
                cnt = 0
                for loc in nearby:
                    cnt += check(lines,pos,loc)
                if cnt < 4:
                    #print(f"Roll at {pos} is accessible")
                    removes.append(pos)
    if len(removes) == 0:
        done = True
    else:
        for r in removes:
            #lines[r[Y]][r[X]] = 'x'
            orig = lines[r[Y]]
            lines[r[Y]] = orig[:r[X]] + 'x' + orig[r[X]+1:]
            rcnt += 1
        removes = []

print(rcnt)
