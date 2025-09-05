def sum(*numbers):
    total = 0
    for numb in numbers:
        total += numb
    return total

print(sum(1, 2, 3, 4, 5)) 
print(sum(12, 15))
