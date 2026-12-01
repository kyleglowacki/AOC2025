from aocd import get_data
import math
import ast
import itertools

data = get_data(day=10, year=2025)
str_lines = data.split('\n')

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

from collections import deque
import pulp


def min_button_presses(counters, buttons):
    """
    counters: list of target counter values, e.g., [51,38,12,...]
    buttons: list of lists, each sublist indicates which counters it increments
    """
    n_buttons = len(buttons)
    n_counters = len(counters)

    # define ILP problem
    prob = pulp.LpProblem("MinButtonPresses", pulp.LpMinimize)

    # define variables: x[i] = number of presses of button i
    x = [pulp.LpVariable(f"x{i}", lowBound=0, cat="Integer") for i in range(n_buttons)]

    # objective: minimize total presses
    prob += pulp.lpSum(x)

    # constraints: counters must match targets
    for j in range(n_counters):
        prob += pulp.lpSum(x[i] for i in range(n_buttons) if j in buttons[i]) == counters[j]

    # solve ILP
    prob.solve(pulp.PULP_CBC_CMD(msg=False))

    if pulp.LpStatus[prob.status] != "Optimal":
        raise ValueError("No solution found!")

    # return total presses
    return int(sum(var.varValue for var in x))

def min_button_presses_bfs(counters, buttons):
    """
    counters: list of target counter values, e.g., [3,5,4,7]
    buttons: list of lists, each sublist indicates which counters it increments
             e.g., [[3], [1,3], [2,3], [0,2], [0,1]]
    """
    target = tuple(counters)
    n = len(counters)
    start = tuple([0]*n)
    visited = {start: 0}  # state -> presses
    q = deque([start])

    while q:
        state = q.popleft()
        presses = visited[state]
        if state == target:
            print("Found a minimum")
            return presses
        for btn in buttons:
            new_state = list(state)
            for idx in btn:
                new_state[idx] += 1
            new_state_t = tuple(new_state)
            if new_state_t not in visited:
                visited[new_state_t] = presses + 1
                q.append(new_state_t)
    return None  # should not happen if solution exists

# parse joltage requirements
def parse_joltage(joltage_str):
    joltage_str = joltage_str.replace('{','[').replace('}',']')
    return list(ast.literal_eval(joltage_str))
    
p = []
j = []
b = []
s = []
total = 0
for line in str_lines:
    all = line.split()
    patt = all[0]
    joltage = all[-1]
    butt = all[1:-1]
    p.append(parse_lights(patt))
    j.append(parse_joltage(joltage))
    print(f"Joltage = {j[-1]}")
    b.append(parse_buttons(butt))
    print(f"Butt = {parse_buttons(butt)}")
    presses = min_button_presses(parse_joltage(joltage), parse_buttons(butt))
    print(f"{presses} ==> {total}")
    total += presses
lines = []

ll = len(p)
for idx in range(ll):
    print(f"Working on machine {idx}")
    lights = list(range(len(p[idx])))
    buttons = list(range(len(b[idx])))
    all_combos = []
    s.append([])
    for r in range(1,len(b[idx])+1):
        all_combos.extend(list(itertools.combinations(buttons, r)))
        
    for combo in all_combos:
        success = test_combo(p[idx], combo, b[idx])
        if success:
            print(f"Found one for machine {idx} = {combo}")
            s[idx].append([len(combo), combo])
    s[idx].sort()
    print(f"Best of {idx} is {s[idx][0]}")
bb = 0
for idx in range(ll):
    bb += s[idx][0][0]

# PArt 1
print(bb)
# Part 2
print(total)

