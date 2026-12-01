from aocd import get_data

data = get_data(day=7, year=2025)
lines = data.split('\n')


lines2 = [".......S.......",
         "...............",
         ".......^.......",
         "...............",
         "......^.^......",
         "...............",
         ".....^.^.^.....",
         "...............",
         "....^.^...^....",
         "...............",
         "...^.^...^.^...",
         "...............",
         "..^...^.....^..",
         "...............",
         ".^.^.^.^.^...^.",
         "..............."]

def set_letter(word, letter, idx):
    return word[:idx] + letter + word[idx+1:]

counts = [[0 for _ in range(len(lines[0]))] for _ in range(len(lines))]

split_count = 0
for y,line in enumerate(lines):
    for x,spot in enumerate(line):
        if spot == ".":
            # propagate | down to here
            if y > 0:
                if lines[y-1][x] == '|':
                    lines[y] = set_letter(lines[y],'|',x)
                    counts[y][x] += counts[y-1][x]
            # propagate S to | down to here
            if y > 0:
                if lines[y-1][x] == 'S':
                    lines[y] = set_letter(lines[y],'|',x)
                    counts[y][x] = 1
        if spot == '^':
            # If above is |, increase split count
            above_count = 0
            if y > 0:
                if lines[y-1][x] == '|':
                    split_count += 1
                    above_count = counts[y-1][x]
            # Also update left and right to be | (if they were .)
            if y > 0:
                lines[y] = set_letter(lines[y],'|',x-1)
                counts[y][x-1] += above_count
                lines[y] = set_letter(lines[y],'|',x+1)
                counts[y][x+1] += above_count

                # Replace ^ with A
                lines[y] = set_letter(lines[y],'A',x)
            

print(lines)
print(f"Split Count = {split_count}")
print(f"Counts = {counts}")
sc = sum(counts[-1])
print(sc)
# Too high 1233724604973020472025216
# Too low               267106466993


