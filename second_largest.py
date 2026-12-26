def second_largest(numbers):
    large = float("-inf")
    second = float("-inf")
    for num in numbers:
        if num > large:
            second = large
            large = num
        elif num > second and num != large:
            second = num
    return second
print(second_largest([12, 34, 4, 56, 89, 9]))
print(second_largest([89, 89, 56]))
print(second_largest([89, 56]))