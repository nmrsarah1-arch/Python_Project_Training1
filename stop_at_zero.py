numbers = [4, 66, 56, 44, 0, 45, 12]
result = 1

for num in numbers:
    if num == 0:
        break
    result *= num

print(result)