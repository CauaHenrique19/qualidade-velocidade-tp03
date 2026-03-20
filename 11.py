import random


def quickselect(arr, k):
    if len(arr) == 1:
        return arr[0]

    pivot = arr[-1]
    left = [x for x in arr[:-1] if x <= pivot]
    right = [x for x in arr[:-1] if x > pivot]

    if k < len(left):
        return quickselect(left, k)
    if k == len(left):
        return pivot
    return quickselect(right, k - len(left) - 1)


def mediana(arr):
    return quickselect(arr[:], len(arr) // 2)


if __name__ == "__main__":
    exemplos = [
        [3, 1, 4, 1, 5, 9, 2, 6],
        [7, 2, 10, 15, 3, 8, 1],
        list(range(20, 0, -1)),
        random.sample(range(1, 101), 15),
    ]

    for arr in exemplos:
        ordenado = sorted(arr)
        k_mediana = len(arr) // 2
        elem = quickselect(arr[:], k_mediana)
        med = mediana(arr)
        print(f"arr={arr}")
        print(f"  ordenado={ordenado}")
        print(f"  k={k_mediana} -> quickselect={elem} | mediana={med}")
        print()
