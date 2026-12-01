from aocd import get_data
import re

data = get_data(day=2, year=2025)

#print(data)

lines = data.split()
#lines = ['11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124']
#print(len(lines))

patt_part1 = r"^(\d+)\1$"
patt_part2 = r"^(\d+)\1+$"

rngs = lines[0].split(',')

sum1 = 0
sum2 = 0

for r in rngs:
    print(f"Starting {r}")
    s,e = r.split('-')

    si = int(s)
    ei = int(e)

    for idx in range(si,ei):
        matches1 = re.match(patt_part1, str(idx))
        if matches1 is not None:
            sum1 += idx
        matches2 = re.match(patt_part2, str(idx))
        if matches2 is not None:
            sum2 += idx
            
    print(f"Done with {r}")

print(sum1)
print(sum2)
