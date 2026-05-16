N = int(input())

courses = set(input().split())

for _ in range(N-1):
    courses &= set(input().split())

print(len(courses))