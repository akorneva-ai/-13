first = set(input().split())
second = set(input().split())
num = input()

final = first & second

print(num in final)