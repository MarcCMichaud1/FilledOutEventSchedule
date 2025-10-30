def collatz_length(n):
    count = 1
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        count += 1
    return count


# Find number under 1000 with longest Collatz sequence
max_length = 0
starting_number = 0


for i in range(1, 1001):
    length = collatz_length(i)
    if length > max_length:
        max_length = length
        starting_number = i


print(starting_number, max_length)
