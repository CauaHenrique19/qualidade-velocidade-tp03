def power(x, y):
    if y == 0:
        return 1
    if y == 1:
        return x
    if y < 0:
        return 1 / power(x, -y)
    return x * power(x, y - 1)


if __name__ == "__main__":
    casos = [
        (2, 10),
        (3, 0),
        (5, 1),
        (2, -3),
        (10, -2),
        (3, 4),
        (0, 5),
        (7, 3),
    ]
    for x, y in casos:
        resultado = power(x, y)
        print(f"power({x}, {y}) = {resultado}")
