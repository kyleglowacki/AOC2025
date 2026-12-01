from aocd import get_data

data = get_data(day=1, year=2025)

#print(data)

lines = data.split()
#lines = ["L68","L30","R48","L5","R60","L55","L1","L99","R14","L82"]
#print(len(lines))

opt = 1

dial = 50

pwd = 0

for l in lines:
    if l[0] == "L":
        opt = -1
    else:
        opt = 1

    num = int(l[1:])
    adj = num * opt
    print(f"Adjust {adj} dial {dial} to {dial+adj}")

    while adj > 0:
        dial += 1
        if dial == 100:
            dial = 0
        if dial == 0:
            pwd += 1
        adj -= 1
    while adj < 0:
        dial -= 1
        if dial < 0:
            dial = 99
        if dial == 0:
            pwd += 1
        adj += 1
            
    
    print(f"Password = {pwd}")
