def remove_duplicates(numbers):
    duplicate = []
    for num in numbers:
        if num not in duplicate:
            duplicate.append(num)
    return duplicate

print(remove_duplicates([4, 2, 4, 7, 2, 9]))