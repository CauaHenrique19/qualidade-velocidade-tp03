import random


def quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[-1]
    left = [x for x in arr[:-1] if x <= pivot]
    right = [x for x in arr[:-1] if x > pivot]
    return quicksort(left) + [pivot] + quicksort(right)


if __name__ == "__main__":
    cenarios = {
        "ordenado":   list(range(1, 11)),
        "invertido":  list(range(10, 0, -1)),
        "aleatorio":  random.sample(range(1, 101), 10),
        "duplicatas": [3, 1, 4, 1, 5, 9, 2, 6, 5, 3],
    }

    for nome, arr in cenarios.items():
        resultado = quicksort(arr)
        print(f"{nome:12s}: {arr} -> {resultado}")
