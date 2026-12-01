from aocd import get_data
import copy

data = get_data(day=5, year=2025)
lines = data.split()
#print(lines)
lines2 = ["3-5","10-14","16-20","12-18","1","5","8","11","17","32"]


fresh_count = 0

def between(i,rs,re):
    return rs <= i and re >= i

def merge_ranges(orig):
    done = False
    num_updates = 0
    while not done:
        # new list
        num_updates = 0
        output = []
        #print(f"Number of Ranges = {len(orig)}")
        #print(f"Ranges = {orig}")
        # Add or update each item.
        for o_rng in orig:
            found = False
            for i,r in enumerate(output):
                # add or update
                rs = r[0]
                re = r[1]
                if between(o_rng[0],rs,re):
                    # overlap!
                    re = max(re,o_rng[1])
                    #print(f"Updating range {rs},{re}")
                    output[i] = [rs,re]
                    found = True
                    num_updates += 1
                elif between(o_rng[1],rs,re):
                    #import pdb;pdb.set_trace()
                    rs = min(rs,o_rng[0])
                    #print(f"Updating range {rs},{re}")
                    output[i] = [rs,re]
                    found = True
                    num_updates += 1
            if not found:
                #print(f"Can not merge, just copy {o_rng}")
                copied = copy.deepcopy(o_rng)
                output.append(copied)

        # If no updates then done
        done = num_updates == 0
        if num_updates > 0:
            # Reset for next iteration
            orig = copy.deepcopy(output)
            output = []
    return output




def add_range(local_fresh, s, e):
    local_fresh.append([s,e])
    return local_fresh


def check_ranges(fresh, value):
    for r in fresh:
        #print(f"Checking if {value} between {r}")
        if between(value, r[0], r[1]):
            #print("IN RANGE")
            return True
    return False

def comp_p2(rngs):
    total_fresh = 0
    for r in rngs:
        #print(f"Adding {r} to {total_fresh}")
        total_fresh += r[1] - r[0] + 1
    return total_fresh

fresh = []
do_ranges = True
for line in lines:
    if do_ranges:
        try:
            #print(line)
            s,e = line.split('-')
            s = int(s)
            e = int(e)
            fresh = add_range(fresh, s, e)
        except ValueError:
            do_ranges = False
            fresh.sort()
            #print(fresh)
            min_fresh = merge_ranges(fresh)
            #print(min_fresh)

    if not do_ranges:
        value = int(line)
        #print(f"Checking if {value}")
        if check_ranges(min_fresh, value):
            fresh_count += 1
print(f"Number of select ingredients that are fresh - {fresh_count}")

# Compute Part 2
print(f"Total of Fresh = {comp_p2(fresh)}")    
print(f"Total of Fresh = {comp_p2(min_fresh)}")    
