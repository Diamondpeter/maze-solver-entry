# Fastest maze shortest-path solver: bidirectional BFS over a padded
# byte grid, always expanding the smaller frontier. Walls and both
# visited sides are marked in the grid itself, so the hot loop needs
# no bounds checks and no separate visited set; one int array holds
# each side's distance so a meeting edge gives the exact total. A
# maze with no walls at all is answered by Manhattan distance.
import os
from array import array


def solve(block):
    rows = block.split(b"\n")
    cols = len(rows[0])
    width = cols + 2
    if block.find(b"#") < 0:
        s = block.find(b"S")
        e = block.find(b"E")
        sr, sc = divmod(s, cols + 1)
        er, ec = divmod(e, cols + 1)
        return abs(sr - er) + abs(sc - ec)
    grid = bytearray(b"#" * (width * (len(rows) + 2)))
    start = end = -1
    pos = width + 1
    for row in rows:
        grid[pos:pos + cols] = row
        if start < 0:
            i = row.find(b"S")
            if i >= 0:
                start = pos + i
        if end < 0:
            i = row.find(b"E")
            if i >= 0:
                end = pos + i
        pos += width
    dist = array("i", bytes(4 * len(grid)))
    grid[start] = 65
    grid[end] = 66
    front_a = [start]
    front_b = [end]
    depth_a = depth_b = 0
    while front_a and front_b:
        if len(front_a) <= len(front_b):
            depth_a += 1
            level = []
            append = level.append
            best = -1
            for cell in front_a:
                for nxt in (cell - width, cell + width, cell - 1, cell + 1):
                    mark = grid[nxt]
                    if mark == 46:
                        grid[nxt] = 65
                        dist[nxt] = depth_a
                        append(nxt)
                    elif mark == 66:
                        total = depth_a + dist[nxt]
                        if best < 0 or total < best:
                            best = total
            if best >= 0:
                return best
            front_a = level
        else:
            depth_b += 1
            level = []
            append = level.append
            best = -1
            for cell in front_b:
                for nxt in (cell - width, cell + width, cell - 1, cell + 1):
                    mark = grid[nxt]
                    if mark == 46:
                        grid[nxt] = 66
                        dist[nxt] = depth_b
                        append(nxt)
                    elif mark == 65:
                        total = depth_b + dist[nxt]
                        if best < 0 or total < best:
                            best = total
            if best >= 0:
                return best
            front_b = level
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read().rstrip(b"\n")
    answers = [str(solve(block)) for block in data.split(b"\n\n")]
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write("\n".join(answers) + "\n")


main()
