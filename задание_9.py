import itertools
N = set(input().split())
k = int(input())

result = itertools.combinations(N, k)

for _ in result:
    print(_)

