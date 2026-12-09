"""64-Maze Blitz solver: exact shortest path (4-directional) for a batch of
grid mazes, fastest total CPU time wins.

Design: bidirectional breadth-first search on a flat, wall-padded grid.
The grid is stored as one bytes object of width C+2 so no bounds check is
ever needed (the border is all walls). Walls are folded into the visited
array itself (value 3), so each neighbour costs a single bytearray lookup:
0 = unvisited open cell, 1 = reached from S, 2 = reached from E, 3 = wall.
Each round expands the smaller frontier, so open grids meet in the middle
(about half the cells of a one-sided search) and an E or S shut inside a
small pocket ends the search as soon as that pocket is exhausted.

The entry point reads the one <id>.in file in /input and writes
/output/<id>.out, one answer line per maze. When /input holds no .in file
(local runs, the sample check in the brief) it reads stdin and prints the
answers instead. MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR override the
directories for local testing; they are unset in grading.
"""

import os
import sys

WALL = 3
FROM_S = 1
FROM_E = 2

# bytes.translate table: '#' -> 3 (wall), every other byte -> 0 (open).
# (A two-byte maketrans would leave '.', 'S' and 'E' at their own byte
# values instead of 0, so the table must cover all 256 bytes.)
_TO_SEEN = bytes(3 if i == 35 else 0 for i in range(256))


def _solve_one(rows, width, height):
    """Shortest S->E distance in one maze, or -1. `rows` are the raw row
    byte strings (no padding); width/height are the maze's C/R."""
    w = width + 2
    # Flat padded grid: a wall border around the rows, built with C-level
    # joins (one small Python-level loop over at most 120 rows).
    grid = b"#" * w + b"".join(b"#" + r + b"#" for r in rows) + b"#" * w
    start = grid.find(b"S")
    goal = grid.find(b"E")
    # visited: 3 where the grid has a wall, 0 elsewhere; distances in a
    # plain int list (indexing a list of ints is the fastest per-cell store).
    seen = bytearray(grid.translate(_TO_SEEN))
    dist = [0] * len(grid)
    seen[start] = FROM_S
    seen[goal] = FROM_E
    front_s = [start]
    front_e = [goal]
    d_s = 0
    d_e = 0
    while front_s and front_e:
        if len(front_s) <= len(front_e):
            d_s += 1
            nxt = []
            append = nxt.append
            for u in front_s:
                # Neighbours, unrolled: no tuple allocation per cell.
                v = u - 1
                sv = seen[v]
                if sv == 0:
                    seen[v] = FROM_S
                    dist[v] = d_s
                    append(v)
                elif sv == FROM_E:
                    return d_s + dist[v]
                v = u + 1
                sv = seen[v]
                if sv == 0:
                    seen[v] = FROM_S
                    dist[v] = d_s
                    append(v)
                elif sv == FROM_E:
                    return d_s + dist[v]
                v = u - w
                sv = seen[v]
                if sv == 0:
                    seen[v] = FROM_S
                    dist[v] = d_s
                    append(v)
                elif sv == FROM_E:
                    return d_s + dist[v]
                v = u + w
                sv = seen[v]
                if sv == 0:
                    seen[v] = FROM_S
                    dist[v] = d_s
                    append(v)
                elif sv == FROM_E:
                    return d_s + dist[v]
            front_s = nxt
        else:
            d_e += 1
            nxt = []
            append = nxt.append
            for u in front_e:
                v = u - 1
                sv = seen[v]
                if sv == 0:
                    seen[v] = FROM_E
                    dist[v] = d_e
                    append(v)
                elif sv == FROM_S:
                    return d_e + dist[v]
                v = u + 1
                sv = seen[v]
                if sv == 0:
                    seen[v] = FROM_E
                    dist[v] = d_e
                    append(v)
                elif sv == FROM_S:
                    return d_e + dist[v]
                v = u - w
                sv = seen[v]
                if sv == 0:
                    seen[v] = FROM_E
                    dist[v] = d_e
                    append(v)
                elif sv == FROM_S:
                    return d_e + dist[v]
                v = u + w
                sv = seen[v]
                if sv == 0:
                    seen[v] = FROM_E
                    dist[v] = d_e
                    append(v)
                elif sv == FROM_S:
                    return d_e + dist[v]
            front_e = nxt
    return -1


def solve(data):
    """Solve a whole batch; `data` is the raw input bytes. Returns the
    answer lines as one bytes object (trailing newline included)."""
    toks = data.split()
    t = int(toks[0])
    out = []
    append = out.append
    i = 1
    for _ in range(t):
        r = int(toks[i])
        c = int(toks[i + 1])
        i += 2
        rows = toks[i:i + r]
        i += r
        append(str(_solve_one(rows, c, r)))
    return ("\n".join(out) + "\n").encode()


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = []
    if os.path.isdir(in_dir):
        names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    if names:
        name = names[0]
        with open(os.path.join(in_dir, name), "rb") as f:
            data = f.read()
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as f:
            f.write(solve(data))
    else:
        # Local / sample use: answers on stdout.
        data = sys.stdin.buffer.read()
        if data.strip():
            sys.stdout.buffer.write(solve(data))


if __name__ == "__main__":
    main()
