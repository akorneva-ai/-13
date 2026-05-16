import itertools
N = set(input().split())
print(itertools.permutations(sorted(N)))