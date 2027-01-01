def square(number):
    if not 1 <= number <= 64:
        raise ValueError ("square must be between 1 and 64")
    else:
        return 2 ** (number - 1)
    pass


def total():
    total = 0
    for i in range(1, 65):
        grains_i = square(i)
        total += grains_i
    return total
    pass
