import os

NL_TO_WALL = bytes.maketrans(b"\n", b"#")


def solve_maze(block):
    # A maze with no walls at all: the shortest path is the Manhattan distance.
    if 35 not in block:
        nl = block.find(10)
        stride = (nl if nl >= 0 else len(block)) + 1
        sr, sc = divmod(block.find(83), stride)
        er, ec = divmod(block.find(69), stride)
        return abs(sr - er) + abs(sc - ec)
    nl = block.find(10)
    width = nl if nl >= 0 else len(block)
    stride = width + 1
    # Pad with a wall row above and below; the newline at each row's end
    # becomes a wall, so +-1 / +-stride neighbours never wrap or leave
    # the grid. Visited cells are overwritten with walls in place.
    g = bytearray(b"#" * stride)
    g += block.translate(NL_TO_WALL)
    if block[-1:] != b"\n":
        g += b"#"
    g += b"#" * stride
    start = g.find(83)
    goal = g.find(69)
    g[start] = 35
    front = [start]
    dist = 0
    while front:
        dist += 1
        nxt = []
        append = nxt.append
        for cell in front:
            n = cell - stride
            if g[n] != 35:
                if n == goal:
                    return dist
                g[n] = 35
                append(n)
            n = cell + stride
            if g[n] != 35:
                if n == goal:
                    return dist
                g[n] = 35
                append(n)
            n = cell - 1
            if g[n] != 35:
                if n == goal:
                    return dist
                g[n] = 35
                append(n)
            n = cell + 1
            if g[n] != 35:
                if n == goal:
                    return dist
                g[n] = 35
                append(n)
        front = nxt
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    answers = [str(solve_maze(block)) for block in data.split(b"\n\n")]
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "wb") as f:
        f.write(("\n".join(answers) + "\n").encode())


main()
