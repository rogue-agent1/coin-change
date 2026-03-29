#!/usr/bin/env python3
"""Coin change problem. Zero dependencies."""

def min_coins(coins, amount):
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0; parent = [-1] * (amount + 1)
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a and dp[a - c] + 1 < dp[a]:
                dp[a] = dp[a - c] + 1; parent[a] = c
    if dp[amount] == float("inf"): return -1, []
    result = []; a = amount
    while a > 0: result.append(parent[a]); a -= parent[a]
    return dp[amount], result

def count_ways(coins, amount):
    dp = [0] * (amount + 1); dp[0] = 1
    for c in coins:
        for a in range(c, amount + 1):
            dp[a] += dp[a - c]
    return dp[amount]

def all_combinations(coins, amount):
    result = []
    def backtrack(remaining, start, current):
        if remaining == 0: result.append(current[:]); return
        for i in range(start, len(coins)):
            if coins[i] <= remaining:
                current.append(coins[i])
                backtrack(remaining - coins[i], i, current)
                current.pop()
    backtrack(amount, 0, [])
    return result

if __name__ == "__main__":
    n, coins = min_coins([1,5,10,25], 41)
    print(f"Min coins: {n}, using: {coins}")
