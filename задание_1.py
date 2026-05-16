sequence = list(map(int, input().split()))
number = int(input())
count = 0

for num in sequence:
    if num == number:
        count += 1

if count > 1:
    print("Число принадлежит к множеству повторяющихся чисел")
else:
    print("Число не принадлежит к множеству повторяющихся чисел")