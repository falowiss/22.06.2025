import random

with open('numbers.txt', 'w') as f:
    for _ in range(100):
        f.write(f"{random.randint(1, 1000)}\n")

even_nums = []
odd_nums = []

with open('numbers.txt', 'r') as f:
    for line in f:
        num = int(line.strip())
        if num % 2 == 0:
            even_nums.append(num)
        else:
            odd_nums.append(num)

with open('even.txt', 'w') as f:
    for num in even_nums:
        f.write(f"{num}\n")

with open('odd.txt', 'w') as f:
    for num in odd_nums:
        f.write(f"{num}\n")

def analyze(filename, nums):
    count = len(nums)
    total = sum(nums)
    avg = total / count if count > 0 else 0
    print(f"{filename}: кол-во={count}, сумма={total}, среднее={avg:.2f}")

analyze("even.txt", even_nums)
analyze("odd.txt", odd_nums)