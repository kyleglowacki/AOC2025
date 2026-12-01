from aocd import get_data
import math
import ast
import itertools

data = get_data(day=12, year=2025)
str_lines = data.split('\n')

def xyz(line):
    x,y,z = line.split(',')
    x = int(x)
    y = int(y)
    z = int(z)
    return x,y,z

def xy(line):
    x,y = line.split(',')
    x = int(x)
    y = int(y)
    return x,y

def rect2(x1,y1,x2,y2):
    return (abs(x2-x1)+1) * (abs(y2-y1)+1)
    
def rect(l1,l2):
    return rect2(l1[0],l1[1],l2[0],l2[1])
    
def dist3(x1,y1,z1, x2,y2,z2):
    return math.sqrt(pow(x2-x1,2) + pow(y2-y1,2) + pow(z2-z1,2))

def dist(l1,l2):
    return dist3(l1[0],l1[1],l1[2],l2[0],l2[1],l2[2])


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

def parse_lights(pat):
    ans = []
    for let in range(1,len(pat)):
        if pat[let] == '.':
            ans.extend([0])
        if pat[let] == '#':
            ans.extend([1])
    return ans

def parse_buttons(butts):
    ans = []
    for but in butts:
        but = but.replace('(','[')
        but = but.replace(')',']')
        butt_list = ast.literal_eval(but)
        ans.append(butt_list)
    return ans

def test_combo(l, c, buttons):
    #print(f"Test Lights - {l}")
    #print(f"Test Combo - {c}")
    #print(f"Test Buttons - {buttons}")
    patt = [0] * len(l)
    # C is a list of buttons to push
    #print(patt)
    for item in c:
        #print(f"Using {item} from {combo}")
        switches = buttons[item-1]
        #print(f"{item} specifies using button pattern {switches}")
        # Each button is a list of wires to switch
        for i,wire in enumerate(switches):
            patt[wire] = (patt[wire] + 1) % 2
        #print(patt)
    for i,wire in enumerate(l):
        if patt[i] != wire:
            return False
    return True

print(str_lines)

p = []
for l in range(6):
    shape = []
    shape.append(str_lines[l*5+1])
    shape.append(str_lines[l*5+2])
    shape.append(str_lines[l*5+3])
    p.append(shape)

trees = []
for line in range(30,len(str_lines)):
    size, c1,c2,c3,c4,c5,c6 = str_lines[line].split(' ')
    trees.append([size, c1,c2,c3,c4,c5,c6])

print(trees[-1])
count = 0
for tree in trees:
    x,y = tree[0][:-1].split('x')
    print(f"{x} x {y}")
    x = int(x)
    x = (x // 3) * 3
    y = int(y)
    y = (y // 3) * 3
    print(f"{x} x {y}")
    area = x * y
    c1 = int(tree[1])
    c2 = int(tree[2])
    c3 = int(tree[3])
    c4 = int(tree[4])
    c5 = int(tree[5])
    c6 = int(tree[6])
    s = c1+c2+c3+c4+c5+c6
    if area // 9 >= s:
        print(f"Area = {area} / 9 >= {s}")
        count += 1
    else:
        print(f"Area = {area} / 9 < {s}")
print(f"Number that fit = {count}")



