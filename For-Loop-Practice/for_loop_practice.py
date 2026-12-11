# 1. Print numbers from 1 to 10
for i in range(1, 11):
    print(i)

# 2. Print even numbers from 1 to 20
for i in range(1, 21):
    if i % 2 == 0:
        print(i)

# 3. Print odd numbers from 1 to 30
for i in range(1, 31):
    if i % 2 != 0:
        print(i)

# 4. Sum of numbers from 1 to 10
total = 0
for i in range(1, 11):
    total += i

print("Sum =", total)