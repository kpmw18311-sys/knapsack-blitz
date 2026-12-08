import os
import sys
from bisect import bisect_right

CAP = 2000000


def solve_capacity(items, W):
    dp = [0] * (W + 1)
    n = W + 1
    for wt, v in items:
        if wt > W:
            continue
        r = n - wt
        if r <= 0:
            continue
        dp[wt:] = list(map(max, dp[wt:], map(v.__add__, dp[:r])))
    return dp[W]


def solve_value(items, W):
    total = 0
    for _, v in items:
        total += v
    if total == 0:
        return 0
    big = W + 1
    dp = [big] * (total + 1)
    dp[0] = 0
    for wt, v in items:
        if wt > W or v == 0:
            continue
        r = total + 1 - v
        dp[v:] = list(map(min, dp[v:], map(wt.__add__, dp[:r])))
    best = 0
    for s in range(total, -1, -1):
        if dp[s] <= W:
            best = s
            break
    return best


def solve_pairs(items, W):
    # 通用 Pareto 前沿：按重量保留最大价值
    front = {0: 0}
    for wt, v in items:
        if wt > W:
            continue
        cand = front
        add = {}
        for w, val in cand.items():
            nw = w + wt
            if nw > W:
                continue
            nv = val + v
            old = add.get(nw)
            if old is None or nv > old:
                add[nw] = nv
        for nw, nv in add.items():
            old = front.get(nw)
            if old is None or nv > old:
                front[nw] = nv
        if len(front) > 300000:
            keys = sorted(front)
            pruned = {}
            best = -1
            for w in keys:
                val = front[w]
                if val > best:
                    pruned[w] = val
                    best = val
            front = pruned
    keys = sorted(front)
    best = -1
    for w in keys:
        if front[w] > best:
            best = front[w]
    return best


def solve_mitm(items, W):
    n = len(items)
    half = n >> 1
    left = [(0, 0)]
    for i in range(half):
        wt, v = items[i]
        left += [(a + wt, b + v) for a, b in left]
    right = [(0, 0)]
    for i in range(half, n):
        wt, v = items[i]
        right += [(a + wt, b + v) for a, b in right]

    right = [(a, b) for a, b in right if a <= W]
    right.sort()
    weights = []
    values = []
    best = -1
    for a, b in right:
        if b > best:
            best = b
            weights.append(a)
            values.append(b)

    ans = 0
    for a, b in left:
        if a > W:
            continue
        room = W - a
        j = bisect_right(weights, room) - 1
        if j >= 0:
            cand = b + values[j]
            if cand > ans:
                ans = cand
    return ans


def solve_case(items, W):
    if not items:
        return 0
    usable = [(w, v) for w, v in items if w <= W]
    if not usable:
        return 0
    n = len(usable)
    total_w = 0
    total_v = 0
    for w, v in usable:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v
    if n <= 30:
        return solve_mitm(usable, W)
    if n * W <= CAP:
        return solve_capacity(usable, W)
    if n * total_v <= CAP:
        return solve_value(usable, W)
    return solve_pairs(usable, W)


def main():
    in_dir = os.environ.get("IN_DIR", "/input")
    out_dir = os.environ.get("OUT_DIR", "/output")
    names = sorted(f for f in os.listdir(in_dir) if f.endswith(".in"))
    for name in names:
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
        nums = list(map(int, data.split()))
        pos = 0
        t = nums[pos]
        pos += 1
        out = []
        for _ in range(t):
            n = nums[pos]
            W = nums[pos + 1]
            pos += 2
            items = []
            for _ in range(n):
                items.append((nums[pos], nums[pos + 1]))
                pos += 2
            out.append(str(solve_case(items, W)))
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w", newline="\n") as fh:
            fh.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
