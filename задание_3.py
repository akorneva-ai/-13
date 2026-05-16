like_Sladkoezkin = set(input().split())
N = int(input())

for _ in range(N):
    likes_friends = set(input().split())
    like_Sladkoezkin -= likes_friends

print(len(like_Sladkoezkin))
