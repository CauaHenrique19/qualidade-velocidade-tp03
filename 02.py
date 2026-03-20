import math


def factor(x, lowest=2):
    if x < 0:
        return [-1] + factor(-x, lowest)
    if x in (0, 1):
        return [x]
    if lowest > math.isqrt(x):
        return [x]
    if x % lowest == 0:
        return [lowest] + factor(x // lowest, lowest)
    return factor(x, lowest + 1)


if __name__ == "__main__":
    valores = [0, 1, -12, 12, 13, 36, 100, 97, 360]
    for v in valores:
        print(f"factor({v}) = {factor(v)}")
