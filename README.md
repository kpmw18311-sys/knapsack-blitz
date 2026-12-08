# 0/1 Knapsack Blitz solver

[![bounty](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/kpmw18311-sys/knapsack-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/kpmw18311-sys/knapsack-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Entry for [The 0/1 Knapsack Blitz](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) on make.fun. Python 3.13, standard library only.

Reads every `/input/<id>.in`, solves each 0/1 knapsack case exactly and writes the optimal value per case to `/output/<id>.out`.

## Method selection

Each case meets at least one of the four bounds, so the solver picks the cheapest exact method per case:

1. every usable item fits (`sum(weight) <= W`): the answer is the total value, no table at all;
2. at most 30 usable items: meet in the middle, both halves enumerated, the second half sorted with a running prefix maximum and probed by bisection;
3. `n * W <= 2e6`: capacity DP with slice-parallel updates, `map(max, ...)` over whole array slices so the inner loop runs in C rather than in a Python loop;
4. `n * totalValue <= 2e6`: value DP, `dp[value] = min weight`, same slice-parallel update, then the largest reachable value under `W`;
5. otherwise a Pareto frontier over reachable `(weight, value)` pairs.

Weights above the capacity are dropped before any method runs.

## Run locally

```sh
IN_DIR=input OUT_DIR=output python3 main.py
```
