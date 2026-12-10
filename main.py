import os
import sys
from bisect import bisect_right
from math import gcd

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
    for s in range(total, -1, -1):
        if dp[s] <= W:
            return s
    return 0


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
        j = bisect_right(weights, W - a) - 1
        if j >= 0:
            cand = b + values[j]
            if cand > ans:
                ans = cand
    return ans


def solve_pairs(items, W):
    front = {0: 0}
    for wt, v in items:
        if wt > W:
            continue
        add = {}
        for w, val in front.items():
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
        if len(front) > 200000:
            keys = sorted(front)
            pruned = {}
            best = -1
            for w in keys:
                val = front[w]
                if val > best:
                    pruned[w] = val
                    best = val
            front = pruned
    return max(front.values())


def solve_case(items, W):
    if not items:
        return 0
    usable = [(w, v) for w, v in items if w <= W]
    if not usable:
        return 0

    total_w = 0
    total_v = 0
    for w, v in usable:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v

    # 重量与容量同除最大公约数：DP 表等比缩小，答案不变
    g = W
    for w, _ in usable:
        g = gcd(g, w)
    if g > 1:
        usable = [(w // g, v) for w, v in usable]
        W //= g

    n = len(usable)
    if n <= 30:
        return solve_mitm(usable, W)

    total_v = 0
    for _, v in usable:
        total_v += v

    # 容量表与价值表都可能可行时，选格子数更少的那个
    cap_ok = n * W <= CAP
    val_g = 0
    for _, v in usable:
        if v:
            val_g = gcd(val_g, v)
    if val_g > 1:
        val_total = total_v // val_g
        val_items = [(w, v // val_g) for w, v in usable]
        val_mult = val_g
    else:
        val_total = total_v
        val_items = usable
        val_mult = 1
    val_ok = n * val_total <= CAP

    if cap_ok and (not val_ok or W <= val_total):
        return solve_capacity(usable, W)
    if val_ok:
        return solve_value(val_items, W) * val_mult
    if cap_ok:
        return solve_capacity(usable, W)
    # 两条 DP 都超预算时，只要容量表还不太大，仍比 Pareto 前沿快得多
    if n * W <= 8000000:
        return solve_capacity(usable, W)
    return solve_pairs(usable, W)


def solve_file(path):
    with open(path, "rb") as fh:
        nums = list(map(int, fh.read().split()))
    t = nums[0]
    pos = 1
    out = []
    for _ in range(t):
        n = nums[pos]; W = nums[pos + 1]; pos += 2
        items = []
        for _ in range(n):
            items.append((nums[pos], nums[pos + 1]))
            pos += 2
        out.append(str(solve_case(items, W)))
    return "\n".join(out) + "\n"


def main():
    in_dir = os.environ.get("IN_DIR", "/input")
    out_dir = os.environ.get("OUT_DIR", "/output")
    for name in sorted(os.listdir(in_dir)):
        if not name.endswith(".in"):
            continue
        res = solve_file(os.path.join(in_dir, name))
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w", newline="\n") as fh:
            fh.write(res)


if __name__ == "__main__":
    main()
