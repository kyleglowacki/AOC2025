from aocd import get_data
import math

data = get_data(day=9, year=2025)
str_lines = data.split('\n')

lines = []

def xy(line):
    x,y = line.split(',')
    x = int(x)
    y = int(y)
    return x,y

for line in str_lines:
    x,y = xy(line)
    lines.append([x,y])

def rect2(x1,y1,x2,y2):
    return (abs(x2-x1)+1) * (abs(y2-y1)+1)
    
def rect(l1,l2):
    return rect2(l1[0],l1[1],l2[0],l2[1])
    
def dist3(x1,y1,z1, x2,y2,z2):
    return math.sqrt(pow(x2-x1,2) + pow(y2-y1,2) + pow(z2-z1,2))

def dist(l1,l2):
    return dist3(l1[0],l1[1],l1[2],l2[0],l2[1],l2[2])


ll = len(lines)
#print(ll)
ds = []
d = [[1000000 for _ in range(ll)] for _ in range(ll)]
for i,y in enumerate(lines):
    for j,x in enumerate(lines):
        if j > i:
            d[i][j] = rect(lines[i],lines[j])
            ds.append([d[i][j], [i,j]])

ds.sort(key=lambda x: x[0])
# Answer for Part 1
print(f"Part 1 answer - {ds[-1][0]}")

def compress_coords(points):
    xs = sorted({x for x,_ in points})
    ys = sorted({y for _,y in points})
    x_map = {x:i for i,x in enumerate(xs)}
    y_map = {y:i for i,y in enumerate(ys)}
    return x_map, y_map, xs, ys


def build_grid(points, x_map, y_map):
    W = len(x_map)
    H = len(y_map)
    grid = [[0]*W for _ in range(H)]  # 0=empty, 1=red/green

    n = len(points)
    for i in range(n):
        x1,y1 = points[i]
        x2,y2 = points[(i+1)%n]  # wrap around
        x1c, y1c = x_map[x1], y_map[y1]
        x2c, y2c = x_map[x2], y_map[y2]

        if x1c == x2c:
            for y in range(min(y1c,y2c), max(y1c,y2c)+1):
                grid[y][x1c] = 1
        else:
            for x in range(min(x1c,x2c), max(x1c,x2c)+1):
                grid[y1c][x] = 1

        grid[y1c][x1c] = 1
        grid[y2c][x2c] = 1

    return grid


def solve_part2_compressed(points):
    x_map, y_map, xs, ys = compress_coords(points)
    grid = build_grid(points, x_map, y_map)

    red_tiles = [(x_map[x], y_map[y]) for x,y in points]
    best = 0
    best_rect = None

    for i in range(len(red_tiles)):
        for j in range(i+1, len(red_tiles)):
            x1,y1 = red_tiles[i]
            x2,y2 = red_tiles[j]
            ax, bx = sorted([x1,x2])
            ay, by = sorted([y1,y2])

            # check all cells inside rectangle
            valid = True
            for y in range(ay, by+1):
                for x in range(ax, bx+1):
                    if grid[y][x] == 0:
                        valid = False
                        break
                if not valid:
                    break

            if valid:
                # map back to original coordinates using sorted lists
                x_low = xs[ax]
                x_high = xs[bx]
                y_low = ys[ay]
                y_high = ys[by]
                area_orig = abs(x_high - x_low + 1)*abs(y_high - y_low + 1)

                if area_orig > best:
                    best = area_orig
                    best_rect = (x_low, y_low, x_high, y_high)
                    print(f"Best {best} for {best_rect}")

    return best, best_rect

# 900096 Too low
# 1462409970 Too low

sa, ore = solve_part2_compressed(lines)
answer = abs(ore[0]-ore[2]) * abs(ore[1]-ore[3])
print(sa)
print(ore)
print(answer)
