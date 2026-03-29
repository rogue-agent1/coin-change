from coin_change import min_coins, count_ways, all_combinations
n, coins = min_coins([1,5,10,25], 41)
assert n == 4  # 25+10+5+1
assert sum(coins) == 41
n2, _ = min_coins([2], 3)
assert n2 == -1
assert count_ways([1,5,10,25], 10) == 4  # 10; 5+5; 5+1*5; 1*10
combos = all_combinations([1,2,5], 5)
assert len(combos) == 4
assert all(sum(c) == 5 for c in combos)
print("coin_change tests passed")
