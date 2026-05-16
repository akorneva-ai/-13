n = int(input())
numbers = set(range(2, n))

for num in range(2, n):
    for num2 in range(num * 2, n, num):
        numbers.discard(num2)

print(numbers)
