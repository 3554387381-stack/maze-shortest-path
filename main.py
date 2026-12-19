import sys
from array import array

def solve_one(R, C, rows):
    grid = b''.join(rows)
    start = grid.find(b'S')
    goal = grid.find(b'E')
    if start < 0 or goal < 0:
        return -1
    if start == goal:
        return 0
    WALL = 35
    vis_f = bytearray(R * C)
    vis_b = bytearray(R * C)
    vis_f[start] = 1
    vis_b[goal] = 1
    front_f = array('i', [start])
    front_b = array('i', [goal])
    dist_f = 0
    dist_b = 0
    last_row_start = (R - 1) * C
    while front_f and front_b:
        # expand smaller frontier
        if len(front_f) <= len(front_b):
            dist_f += 1
            new = array('i')
            append = new.append
            for cur in front_f:
                c = cur % C
                if cur >= C:
                    nb = cur - C
                    if not vis_f[nb] and grid[nb] != WALL:
                        if vis_b[nb]: return dist_f + dist_b
                        vis_f[nb] = 1; append(nb)
                if cur < last_row_start:
                    nb = cur + C
                    if not vis_f[nb] and grid[nb] != WALL:
                        if vis_b[nb]: return dist_f + dist_b
                        vis_f[nb] = 1; append(nb)
                if c > 0:
                    nb = cur - 1
                    if not vis_f[nb] and grid[nb] != WALL:
                        if vis_b[nb]: return dist_f + dist_b
                        vis_f[nb] = 1; append(nb)
                if c + 1 < C:
                    nb = cur + 1
                    if not vis_f[nb] and grid[nb] != WALL:
                        if vis_b[nb]: return dist_f + dist_b
                        vis_f[nb] = 1; append(nb)
            front_f = new
        else:
            dist_b += 1
            new = array('i')
            append = new.append
            for cur in front_b:
                c = cur % C
                if cur >= C:
                    nb = cur - C
                    if not vis_b[nb] and grid[nb] != WALL:
                        if vis_f[nb]: return dist_f + dist_b
                        vis_b[nb] = 1; append(nb)
                if cur < last_row_start:
                    nb = cur + C
                    if not vis_b[nb] and grid[nb] != WALL:
                        if vis_f[nb]: return dist_f + dist_b
                        vis_b[nb] = 1; append(nb)
                if c > 0:
                    nb = cur - 1
                    if not vis_b[nb] and grid[nb] != WALL:
                        if vis_f[nb]: return dist_f + dist_b
                        vis_b[nb] = 1; append(nb)
                if c + 1 < C:
                    nb = cur + 1
                    if not vis_b[nb] and grid[nb] != WALL:
                        if vis_f[nb]: return dist_f + dist_b
                        vis_b[nb] = 1; append(nb)
            front_b = new
    return -1

def main():
    data = sys.stdin.buffer.read().split(b'\n')
    out = []
    i = 0
    n = len(data)
    while i < n:
        line = data[i].strip()
        i += 1
        if not line:
            continue
        parts = line.split()
        if len(parts) < 2:
            continue
        R = int(parts[0]); C = int(parts[1])
        rows = []
        for _ in range(R):
            if i < n:
                row = data[i].rstrip(b'\r')
                i += 1
            else:
                row = b''
            if len(row) < C:
                row = row + b'#' * (C - len(row))
            rows.append(row[:C])
        out.append(str(solve_one(R, C, rows)))
    sys.stdout.write('\n\n'.join(out))
    if out:
        sys.stdout.write('\n')

if __name__ == '__main__':
    main()
