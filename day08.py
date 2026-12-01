from aocd import get_data
import math

data = get_data(day=8, year=2025)
str_lines = data.split('\n')

lines = []

def xyz(line):
    x,y,z = line.split(',')
    x = int(x)
    y = int(y)
    z = int(z)
    return x,y,z

for line in str_lines:
    x,y,z = line.split(',')
    x = int(x)
    y = int(y)
    z = int(z)
    lines.append([x,y,z])

def dist3(x1,y1,z1, x2,y2,z2):
    return math.sqrt(pow(x2-x1,2) + pow(y2-y1,2) + pow(z2-z1,2))

def dist(l1,l2):
    return dist3(l1[0],l1[1],l1[2],l2[0],l2[1],l2[2])


ll = len(lines)
print(len(lines))

d = [[1000000 for _ in range(ll)] for _ in range(ll)]
ds = []
for i,y in enumerate(lines):
    for j,x in enumerate(lines):
        if j > i:
            d[i][j] = dist(lines[i],lines[j])
            ds.append([d[i][j], [i,j]])

ds.sort(key=lambda x: x[0])
#print(ds[0])
#print(ds[-1])


def in_circuit(i, circuits):
    for c in circuits:
        if i in c:
            return True, c
    return False, None

def add_circuit(conn, circuits):
    # Check if either node is in a circuit.
    # if neither:
    #     Add a circuit
    # if one:
    #     Add both to that circuit
    # if both:
    #     Create a new circuit as a combination of those two

    #print(conn)
    b1, c1 = in_circuit(conn[1][0], circuits)
    b2, c2 = in_circuit(conn[1][1], circuits)

    if (not b1) and (not b2):
        circuits.append([conn[1][0], conn[1][1]])
        print(f"Added {conn[1][0]} to {conn[1][1]}")
        print(f"Added {conn[1][1]} to {conn[1][0]}")

    elif b1 and b2:
        # Combine the circuits
        # Remove original c1 and c2 and add in a new combined c1,c2
        if c1 == c2:
            # Both already in the same network
            same = 0
            #print("Already in the same network")
        else:
            c3 = c1 + c2
            circuits.remove(c1)
            circuits.remove(c2)
            circuits.append(c3)
    else:
        if b1:
            # Just b1
            c1.append(conn[1][1])
            print(f"Added {conn[1][1]} to {conn[1][0]}")
        else:
            # Just b2
            c2.append(conn[1][0])
            print(f"Added {conn[1][0]} to {conn[1][1]}")
            
    return circuits
                        
    
                         
# Connect first 1000...
circuits = []
for idx in range(1000):
    #print(f"DS[idx] = {ds[idx]}")
    circuits = add_circuit(ds[idx], circuits)
# Count circuits?
print(len(circuits))
circuits.sort(key=lambda x: len(x))

print(len(circuits[-3]) * len(circuits[-2]) * len(circuits[-1]))


circuits = []
done = False
idx = 0
while not done:
    #print(f"DS[idx] = {ds[idx]}")
    circuits = add_circuit(ds[idx], circuits)
    idx += 1
    if (len(circuits) == 1) and (len(circuits[0]) == 1000):
        done = True
    if idx == len(ds):
        print(f"FINAL {len(circuits)} and {len(circuits[0])}")
        done = True
# 263*654
x1 = lines[70][0]
x2 = lines[654][0]
print(f"Part 2 = {x1} * {x2} = {x1*x2}")
# Too low 328511500
#         9069509600
