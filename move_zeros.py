def move_zeros(numbers):
    count = 0
    nums = []
    for num in numbers:
        if num != 0:
            nums.append(num)
        else:
            count += 1
    for i in range(count):
        nums.append(0)
    return nums 
print(move_zeros([0, 1, 0, 3, 12]))
print(move_zeros([1, 2, 3]))