import itertools
N = set(input().split())

for _ in range(len(N) + 1):
    result = itertools.combinations(N, _)

    for _ in result:
        print(result)
