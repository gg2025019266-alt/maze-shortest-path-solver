import os, sys

def bfs(grid, h, w, start, goal):
    if start == goal:
        return 0
    seen = bytearray(h * w)
    seen[start] = 1
    q = [start]
    head = 0
    d = 0
    total = h * w
    while head < len(q):
        d += 1
        for _ in range(len(q) - head):
            cur = q[head]; head += 1
            x = cur % w
            if x:
                nb = cur - 1
                if not seen[nb] and grid[nb] != 35:
                    if nb == goal: return d
                    seen[nb] = 1; q.append(nb)
            if x + 1 < w:
                nb = cur + 1
                if not seen[nb] and grid[nb] != 35:
                    if nb == goal: return d
                    seen[nb] = 1; q.append(nb)
            nb = cur - w
            if nb >= 0 and not seen[nb] and grid[nb] != 35:
                if nb == goal: return d
                seen[nb] = 1; q.append(nb)
            nb = cur + w
            if nb < total and not seen[nb] and grid[nb] != 35:
                if nb == goal: return d
                seen[nb] = 1; q.append(nb)
    return -1

def solve_maze(rows):
    h = len(rows)
    w = max(len(r) for r in rows)
    grid = b''.join(r.ljust(w, b'#') for r in rows)
    start = grid.find(b'S')
    if start < 0:
        start = grid.find(b's')
    goal = grid.find(b'E')
    if goal < 0:
        goal = grid.find(b'e')
    if start < 0 or goal < 0:
        return -1
    return bfs(grid, h, w, start, goal)

def is_grid(line):
    return bool(line) and all(c in b'#.SEse01' for c in line) and any(c in b'#.SE' for c in line)

def parse(data):
    """Yield mazes (list of byte rows) from any plausible layout:
    [T] then per maze [R C] + R grid rows, or blank-line separated grids,
    or one bare grid."""
    lines = [ln.strip().replace(b' ', b'') for ln in data.splitlines()]
    mazes, i, n = [], 0, len(lines)
    while i < n:
        if not lines[i]:
            i += 1
            continue
        parts = lines[i].replace(b',', b' ').split()
        if all(p.lstrip(b'-').isdigit() for p in parts) and len(parts) <= 2:
            nums = [int(p) for p in parts]
            i += 1
            if len(nums) == 1:
                # either T (count of mazes) or R with C on same grid width
                if i < n and is_grid(lines[i]) and len(lines[i]) != nums[0]:
                    continue  # treat as T, fall through to grid parsing
                rows = []
                while i < n and is_grid(lines[i]) and len(rows) < nums[0]:
                    rows.append(lines[i]); i += 1
                if rows:
                    mazes.append(rows)
                continue
            r = nums[0]
            rows = []
            while i < n and len(rows) < r:
                if is_grid(lines[i]):
                    rows.append(lines[i])
                i += 1
            if rows:
                mazes.append(rows)
            continue
        rows = []
        while i < n and is_grid(lines[i]):
            rows.append(lines[i]); i += 1
        if rows:
            mazes.append(rows)
        else:
            i += 1
    return mazes

def solve_bytes(data):
    return '\n'.join(str(solve_maze(m)) for m in parse(data))

def main():
    inp = os.getenv('MAKEFUN_INPUT_DIR')
    out = os.getenv('MAKEFUN_OUTPUT_DIR')
    if inp and os.path.isdir(inp):
        os.makedirs(out or '/output', exist_ok=True)
        for f in sorted(os.listdir(inp)):
            with open(os.path.join(inp, f), 'rb') as fh:
                ans = solve_bytes(fh.read())
            name = f[:-3] + '.out' if f.endswith('.in') else f + '.out'
            with open(os.path.join(out or '/output', name), 'w') as fh:
                fh.write(ans + '\n' if ans else '')
    else:
        sys.stdout.write(solve_bytes(sys.stdin.buffer.read()))

if __name__ == '__main__':
    main()
