import itertools
nums = [-1, 0, 1, 2, -1, -4]
result = set()

for _ in itertools.combinations(nums, 3):
    if sum(_) == 0:
        result.add(tuple(sorted(_))) #tuple - кортеж, потому что в set нельзя класть списки


final_res = [list(x) for x in result]
print(final_res)