from aocd import get_data

data = get_data(day=6, year=2025)
lines = data.split('\n')

#lines = ["123 328  51 64 ", " 45 64  387 23 ", "  6 98  215 314", "*   +   *   +  "]

ins = []
for line in lines[0:len(lines)-1]:
    numbers = [int(x) for x in line.split()]
    ins.append(numbers)

print(ins)

ops = lines[len(lines)-1].split()
ans = []

print(ops)
for i,op in enumerate(ops):
    #ea = eval(f"{ins[0][i]} {op} {ins[1][i]} {op} {ins[2][i]} {op} {ins[3][i]}")
    ea = eval(f"{ins[0][i]} {op} {ins[1][i]} {op} {ins[2][i]}")
    print(ea)
    ans.append(ea)

# Compute Part 1
#print(f"Values = {ans}")    
total = sum(ans)
print(f"Total = {total}")    


# Reparse the file?
op_idx = len(ops)-1

def build_number(lines, column):
    if lines[0][column] == lines[1][column] and lines[1][column] == lines[2][column] and lines[2][column] == lines[3][column] and lines[3][column] == ' ':
        raise ValueError
    try:
        v0 = int(lines[0][column])
    except ValueError:
        v0 = 0
    try:
        v1 = int(lines[1][column])
    except ValueError:
        v1 = 0
    try:
        v2 = int(lines[2][column])
    except ValueError:
        v2 = 0
    try:
        v3 = int(lines[3][column])
    except ValueError:
        v3 = 0

    value = 0
    if v0 > 0:
        value = v0
    if v1 > 0:
        value = value * 10 + v1
    if v2 > 0:
        value = value * 10 + v2
    if v3 > 0:
        value = value * 10 + v3
    return value


print(len(lines[0]))
print(len(lines[1]))
print(len(lines[2]))
print(len(lines[3]))

idx = len(lines[0])-1
nums = []
answers = []
while idx >= 0:
    print(f"Working on idx = {idx}")
    try:
        num = build_number(lines, idx)
        nums.append(num)
        print(f"({lines[len(lines)-1]})")
        op = lines[len(lines)-1][idx]
        # Finished a number, do the multiply
        if op != ' ':
            if op == '+':
                ans = 0
            else:
                ans = 1
            for n in nums:
                print(f" EVAL = {ans} {op} {n}")
                ans = eval(f"{ans} {op} {n}")
            print(ans)
            answers.append(ans)
            nums = []
    except ValueError:
        print("Finished a number")
    idx -= 1
print(answers)
print(sum(answers))
